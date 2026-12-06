# Início rápido Phi com Microsoft Foundry e o SDK OpenAI

Faça pedidos simples, de múltiplas conversas e de streaming com os Modelos Microsoft Foundry, ou use o Microsoft Foundry Local no seu dispositivo.

Estes exemplos usavam anteriormente Modelos GitHub, que foram descontinuados em julho de 2026.

## Configure o fornecedor

Complete primeiro a [configuração partilhada do Foundry](../../code/README-foundry.md). Esta aborda os pré-requisitos de subscrição Azure e do projeto, implementações, **Cognitive Services OpenAI User** RBAC, `az login`, instalação local e hardware. Defina `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` e as variáveis de implementação no ambiente do processo antes de iniciar os exemplos.

Use o ponto final de recurso `/openai/v1/` para inferência na cloud. Esta versão da API faz parte da URL; não adicione um parâmetro de consulta `api-version` com data. Para inferência local, copie o ponto final público `/v1/` e o ID do modelo carregado completo a partir da CLI.

## Python

A partir da raiz do repositório, instale as dependências fixas e torne o auxiliar partilhado importável:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Em bash, use `export PYTHONPATH="$PWD/code"`. Guarde cada fragmento como `sample.py` e execute `python sample.py` a partir deste terminal.

### Faça um pedido básico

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

### Transmita uma resposta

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

Use a [fábrica de clientes TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) testada para a mesma seleção de fornecedor e autenticação. Na [pasta da extensão](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), execute:

```powershell
npm ci
npm run compile-tests
```

Guarde este exemplo JavaScript como `sample.cjs` nessa pasta e execute `node sample.cjs` no terminal onde configurou as variáveis de ambiente:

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

A fábrica utiliza os pacotes fixados `openai` e `@azure/identity`. Não carrega `.env` automaticamente fora do depurador do VS Code. Consulte o [README da extensão](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) para executar o participante completo do Copilot Chat.

## REST

Para inferência na cloud, use por padrão um token Entra de curta duração. Em bash com o Azure CLI instalado e autenticado:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Para chat de múltiplas conversas, envie as mensagens do utilizador e assistente da conversa conforme mostrado no exemplo Python. Para transmissão, adicione `"stream": true` ao corpo JSON e use `curl --no-buffer`.

Para a alternativa explícita de chave de API, substitua o cabeçalho bearer por `-H "api-key: $FOUNDRY_API_KEY"`. Não imprima tokens nem ative o rastreio da shell. Para inferência local, use `FOUNDRY_LOCAL_ENDPOINT` e `FOUNDRY_LOCAL_MODEL` e omita completamente o cabeçalho de autenticação.

## Uso responsável e referências

A saída do modelo pode estar incorreta. Reveja o conteúdo gerado e configure os filtros de conteúdo da implementação na cloud conforme os seus requisitos.

- [Padrões atuais de migração do SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Ponto final, versionamento, âmbito de token e RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Comando de token Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Comandos Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->