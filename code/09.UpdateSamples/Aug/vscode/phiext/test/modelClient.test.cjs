const assert = require('node:assert/strict');
const http = require('node:http');
const Module = require('node:module');
const { test } = require('node:test');

let handler;
let tokenRequests = 0;
const originalLoad = Module._load;
Module._load = function (name, ...args) {
    if (name === '@azure/identity') {
        return {
            DefaultAzureCredential: class {},
            getBearerTokenProvider: (_credential, scope) => {
                assert.equal(scope, 'https://ai.azure.com/.default');
                return async () => { tokenRequests++; return 'entra-test-token'; };
            },
        };
    }
    if (name === 'vscode') {
        return {
            chat: { createChatParticipant: (_id, callback) => { handler = callback; return {}; } },
            ThemeIcon: class {},
            lm: { selectChatModels: async () => [{
                sendRequest: async () => ({ text: (async function* () { yield 'introduction'; })() }),
            }] },
            LanguageModelChatMessage: { User: content => ({ content }) },
        };
    }
    return originalLoad.call(this, name, ...args);
};
const { createModelClient } = require('../out/modelClient.js');
require('../out/extension.js').activate({ subscriptions: [] });
Module._load = originalLoad;

const cloud = {
    FOUNDRY_ENDPOINT: 'https://example.openai.azure.com/openai/v1/',
    FOUNDRY_MODEL_DEPLOYMENT: 'text-deployment',
    FOUNDRY_VISION_DEPLOYMENT: 'vision-deployment',
};
const completion = {
    id: 'test', object: 'chat.completion', created: 0, model: 'test',
    choices: [{ index: 0, message: { role: 'assistant', content: 'generated-code' }, finish_reason: 'stop' }],
};

test('cloud defaults to refreshing Entra credentials even when a key is present', async () => {
    const { client, model } = createModelClient(false, { ...cloud, FOUNDRY_API_KEY: 'must-not-use' });
    const before = tokenRequests;
    await client.withOptions({
        fetch: async (url, init) => {
            assert.equal(String(url), `${cloud.FOUNDRY_ENDPOINT}chat/completions`);
            assert.equal(new Headers(init.headers).get('authorization'), 'Bearer entra-test-token');
            return Response.json(completion);
        },
    }).chat.completions.create({ model, messages: [{ role: 'user', content: 'hello' }] });
    assert.ok(tokenRequests > before);
});

test('API key fallback is explicit and selects the vision deployment', async () => {
    const { client, model } = createModelClient(true, {
        ...cloud, FOUNDRY_AUTH: 'api-key', FOUNDRY_API_KEY: 'test-key',
    });
    assert.equal(model, 'vision-deployment');
    await client.withOptions({
        fetch: async (_url, init) => {
            assert.equal(new Headers(init.headers).get('authorization'), 'Bearer test-key');
            return Response.json(completion);
        },
    }).chat.completions.create({ model, messages: [{ role: 'user', content: 'hello' }] });
    assert.throws(() => createModelClient(false, { ...cloud, FOUNDRY_AUTH: 'api-key' }), /FOUNDRY_API_KEY/);
});

test('invalid providers, endpoints and missing deployments fail before inference', () => {
    for (const changes of [
        { MODEL_PROVIDER: 'typo' },
        { FOUNDRY_AUTH: 'typo' },
        { FOUNDRY_ENDPOINT: 'http://example.openai.azure.com/openai/v1/' },
        { FOUNDRY_ENDPOINT: 'https://example.org/openai/v1/' },
        { FOUNDRY_ENDPOINT: 'https://example.openai.azure.com/models' },
        { FOUNDRY_ENDPOINT: 'https://user:secret@example.openai.azure.com/openai/v1/' },
        { FOUNDRY_MODEL_DEPLOYMENT: '' },
    ]) {
        assert.throws(() => createModelClient(false, { ...cloud, ...changes }));
    }
    assert.throws(() => createModelClient(false, {
        MODEL_PROVIDER: 'foundry-local', FOUNDRY_LOCAL_ENDPOINT: 'http://example.org/v1/',
    }), /loopback/);
});

test('chat commands preserve prompts and image payloads through the local HTTP API', async t => {
    const requests = [];
    const server = http.createServer(async (req, res) => {
        let body = '';
        for await (const chunk of req) { body += chunk; }
        requests.push({ path: req.url, auth: req.headers.authorization, body: JSON.parse(body) });
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify(completion));
    });
    await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
    t.after(() => new Promise(resolve => server.close(resolve)));
    const names = ['MODEL_PROVIDER', 'FOUNDRY_LOCAL_ENDPOINT', 'FOUNDRY_LOCAL_MODEL',
        'FOUNDRY_LOCAL_VISION_MODEL', 'FOUNDRY_API_KEY'];
    const saved = Object.fromEntries(names.map(name => [name, process.env[name]]));
    t.after(() => {
        for (const name of names) {
            if (saved[name] === undefined) { delete process.env[name]; }
            else { process.env[name] = saved[name]; }
        }
    });
    Object.assign(process.env, {
        MODEL_PROVIDER: 'foundry-local',
        FOUNDRY_LOCAL_ENDPOINT: `http://127.0.0.1:${server.address().port}/v1/`,
        FOUNDRY_LOCAL_MODEL: 'local-text',
        FOUNDRY_LOCAL_VISION_MODEL: 'local-vision',
        FOUNDRY_API_KEY: 'must-not-leave-process',
    });
    const output = [];
    const stream = { progress() {}, markdown: text => output.push(text) };
    for (const [command, prompt] of [
        ['gen', 'write a sorting function'], ['image', 'https://example.org/chart.png'], ['help', ''],
    ]) {
        const result = await handler({ command, prompt }, {}, stream, {});
        assert.equal(result.metadata.command, command);
    }
    assert.deepEqual(output, ['generated-code', 'generated-code', 'introduction']);
    assert.equal(requests.length, 2);
    assert.ok(requests.every(req => req.path === '/v1/chat/completions' && req.auth === 'Bearer local-not-used'));
    assert.equal(requests[0].body.model, 'local-text');
    assert.equal(requests[0].body.messages[0].content, 'You are a coding assistant.Help answer all code generation questions.');
    assert.equal(requests[0].body.messages[1].content, 'write a sorting function');
    assert.equal(requests[1].body.model, 'local-vision');
    assert.equal(requests[1].body.messages[1].content[1].image_url.url, 'https://example.org/chart.png');
    delete process.env.FOUNDRY_LOCAL_VISION_MODEL;
    await assert.rejects(handler({ command: 'image', prompt: 'https://example.org/chart.png' }, {}, stream, {}), /FOUNDRY_LOCAL_VISION_MODEL/);
    assert.equal(requests.length, 2);
});
