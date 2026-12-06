# Phi início rápido com Microsoft Foundry e o SDK OpenAI

Faça solicitações básicas, de várias interações e fluxos de chat usando os Modelos Microsoft Foundry, ou utilize o Microsoft Foundry Local em seu dispositivo.

Esses exemplos usavam anteriormente os Modelos GitHub, que foram descontinuados em julho de 2026.

## Configurar o provedor

Conclua primeiro a [configuração compartilhada do Foundry](../../code/README-foundry.md). Ela cobre pré-requisitos de assinatura do Azure e do projeto, implantações, **Cognitive Services OpenAI User** RBAC, `az login`, instalação local e hardware. Ajuste `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` e as variáveis de implantação no ambiente antes de iniciar os exemplos.

Use o endpoint de recurso `/openai/v1/` para inferência na nuvem. Esta versão da API faz parte da URL; não adicione um parâmetro de consulta `api-version` datado. Para inferência local, copie o endpoint público `/v1/` e o ID completo do modelo carregado via CLI.

## Python

A partir da raiz do repositório, instale as dependências fixadas e torne o helper compartilhado importável:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

No bash, use `export PYTHONPATH="$PWD/code"`. Salve cada trecho como `sample.py` e execute `python sample.py` neste terminal.

### Faça uma requisição básica

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### Continue uma conversa

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### Faça streaming de uma resposta

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript e TypeScript

Use a [fábrica de cliente TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) testada para a mesma seleção de provedor e autenticação. Na [pasta da extensão](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), execute:

```powershell
npm ci
npm run compile-tests
```

Salve este exemplo JavaScript como `sample.cjs` nessa pasta e execute `node sample.cjs` do terminal onde configurou as variáveis de ambiente:

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

A fábrica usa os pacotes fixados `openai` e `@azure/identity`. Ela não carrega `.env` automaticamente fora do depurador do VS Code. Veja o [README da extensão](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) para executar o participante completo do Copilot Chat.

## REST

Para inferência na nuvem, use um token Entra de curta duração por padrão. No bash, com Azure CLI instalado e logado:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Para chat de múltiplas interações, envie as mensagens do usuário e assistente da conversa como mostrado no exemplo Python. Para streaming, adicione `"stream": true` ao corpo JSON e use `curl --no-buffer`.

Para o fallback explícito com chave de API, substitua o cabeçalho bearer por `-H "api-key: $FOUNDRY_API_KEY"`. Não imprima tokens nem habilite rastreamento no shell. Para inferência local, use `FOUNDRY_LOCAL_ENDPOINT` e `FOUNDRY_LOCAL_MODEL`, omitindo completamente o cabeçalho de autenticação.

## Uso responsável e referências

A saída do modelo pode estar incorreta. Revise o conteúdo gerado e configure os filtros de conteúdo da implantação na nuvem conforme suas necessidades.

- [Padrões atuais de migração do SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, versionamento, escopo de token e RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Comando de token da CLI Azure](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Comandos do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->