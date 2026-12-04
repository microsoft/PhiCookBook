import { DefaultAzureCredential, getBearerTokenProvider } from '@azure/identity';
import OpenAI from 'openai';

function required(env: NodeJS.ProcessEnv, name: string): string {
    const value = env[name]?.trim();
    if (!value) {
        throw new Error(`Set ${name} before starting the extension.`);
    }
    return value;
}

export function createModelClient(vision = false, env: NodeJS.ProcessEnv = process.env) {
    const provider = env.MODEL_PROVIDER ?? 'foundry';
    if (provider !== 'foundry' && provider !== 'foundry-local') {
        throw new Error('MODEL_PROVIDER must be foundry or foundry-local.');
    }

    const local = provider === 'foundry-local';
    const endpointName = local ? 'FOUNDRY_LOCAL_ENDPOINT' : 'FOUNDRY_ENDPOINT';
    const endpoint = new URL(required(env, endpointName));
    if (endpoint.username || endpoint.password || endpoint.search || endpoint.hash) {
        throw new Error(`${endpointName} must not contain credentials, query parameters or a fragment.`);
    }
    if (local) {
        if (endpoint.protocol !== 'http:' ||
            !['localhost', '127.0.0.1', '[::1]'].includes(endpoint.hostname)) {
            throw new Error('FOUNDRY_LOCAL_ENDPOINT must be an HTTP loopback URL ending in /v1/.');
        }
    } else if (endpoint.protocol !== 'https:' ||
        !/\.(openai\.azure\.com|services\.ai\.azure\.com)$/.test(endpoint.hostname)) {
        throw new Error('FOUNDRY_ENDPOINT must be an HTTPS Microsoft Foundry resource URL.');
    }
    if (endpoint.pathname.replace(/\/$/, '') !== (local ? '/v1' : '/openai/v1')) {
        throw new Error(`${endpointName} must end in ${local ? '/v1/' : '/openai/v1/'}.`);
    }

    const model = required(env, local
        ? (vision ? 'FOUNDRY_LOCAL_VISION_MODEL' : 'FOUNDRY_LOCAL_MODEL')
        : (vision ? 'FOUNDRY_VISION_DEPLOYMENT' : 'FOUNDRY_MODEL_DEPLOYMENT'));
    let apiKey: string | (() => Promise<string>) = 'local-not-used';
    if (!local) {
        const auth = env.FOUNDRY_AUTH ?? 'entra';
        if (auth === 'entra') {
            apiKey = getBearerTokenProvider(new DefaultAzureCredential(), 'https://ai.azure.com/.default');
        } else if (auth === 'api-key') {
            apiKey = required(env, 'FOUNDRY_API_KEY');
        } else {
            throw new Error('FOUNDRY_AUTH must be entra or api-key.');
        }
    }
    return {
        client: new OpenAI({ baseURL: `${endpoint.href.replace(/\/$/, '')}/`, apiKey }),
        model,
    };
}
