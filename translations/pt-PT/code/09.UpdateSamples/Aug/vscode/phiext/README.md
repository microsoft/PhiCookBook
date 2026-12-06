# Assistente de codificação Phi para Visual Studio Code

Crie um participante Copilot Chat que gere código a partir de texto ou de uma imagem de gráfico. Microsoft Foundry Models é o fornecedor predefinido; Microsoft Foundry Local é o fornecedor opcional no dispositivo.

Este exemplo utilizava anteriormente GitHub Models, que foi descontinuado em julho de 2026.

## Pré-requisitos

Instale Node.js 22 LTS, npm e Visual Studio Code 1.102 ou posterior com acesso a GitHub Copilot Chat. Os SDKs fixos requerem Node.js 22, incluindo no host da extensão. O comando `/help` usa um modelo Copilot; os comandos `/gen` e `/image` usam o fornecedor Foundry selecionado.

Para inferência na cloud, necessita de uma subscrição Azure, um recurso e projeto Foundry, implementações compatíveis de modelos de texto e visão, Azure CLI, e acesso **Cognitive Services OpenAI User** no recurso. Siga o [configuração partilhada Foundry](../../../../README-foundry.md) para implementação, RBAC, autenticação Entra ID, mapeamento de modelos, instalação local, hardware e instruções Codespaces.

## Configurar e executar

1. Num terminal, abra esta pasta a partir do seu checkout:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Edite `.env` com o endpoint do seu recurso e os nomes das implementações. Mantenha `MODEL_PROVIDER=foundry` e `FOUNDRY_AUTH=entra`. Inicie sessão com `az login` neste ambiente. O depurador lê `.env`; as chaves não são armazenadas nas definições VS Code. O endpoint v1 não requer configuração da versão da API com data.
3. Abra esta pasta em VS Code. Execute `npm run compile` e depois carregue em **F5** para lançar o Extension Development Host.
4. Na nova janela, abra Copilot Chat e experimente `@phicoding /help`, `@phicoding /gen Write a Python sorting function` e `@phicoding /image https://YOUR-HOST/chart.png`. Utilize um URL PNG ou JPG acessível com dados de amostra não sensíveis.

Para autenticação por chave apenas quando necessário, defina explicitamente `FOUNDRY_AUTH=api-key` e `FOUNDRY_API_KEY` no seu `.env` ignorado. Nunca faça commit deste ficheiro.

## Utilize Foundry Local

Instale a CLI e inspeccione o catálogo como descrito na [configuração local](../../../../README-foundry.md#configure-a-inferência-local). Execute `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` e `foundry model list --loaded --verbose`. Atualize `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Substitua `PORT` e o ID do modelo pela saída da CLI e reinicie o Extension Development Host. Phi-4-mini é apenas texto. Para `/image`, carregue um modelo cuja saída `foundry model info` confirme suporte de visão, por exemplo `qwen3.5-9b` onde disponível, e defina `FOUNDRY_LOCAL_VISION_MODEL` para o seu ID completo carregado. Caso contrário, o comando reportará uma configuração em falta em vez de enviar imagens para um modelo de texto ou para a cloud.

## Verifique o exemplo

```powershell
npm run test:unit
npm run lint
npm run package
```

Os testes unitários exercitam a fábrica e os três manipuladores de comandos com um endpoint HTTP local simulado e uma API VS Code simulada. Não provam inferência de modelo real nem uma sessão Copilot real. Execute manualmente os três comandos acima contra as suas implementações e modelos locais para verificar a saída gerada. `/gen` e `/image` devolvem código; não executam as funções geradas.

[CAPTURA DE ECRÃ NECESSÁRIA: configuração Foundry autenticada pela Entra e saída /gen.]

[CAPTURA DE ECRÃ NECESSÁRIA: configuração do modelo de visão Foundry Local e saída /image.]

## Implementação e referências

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) mantém os comandos e prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centraliza a seleção do fornecedor, credenciais e nomes dos modelos. As antigas definições de token foram removidas.

Consulte o [guia de migração do SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), a [referência de autenticação v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), a [referência CLI local Foundry](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) e a [API de Chat do VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->