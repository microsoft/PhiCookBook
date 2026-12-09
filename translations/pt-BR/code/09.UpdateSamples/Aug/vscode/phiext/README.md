# Assistente de codificação Phi para Visual Studio Code

Crie um participante Copilot Chat que gera código a partir de texto ou imagem de gráfico. Microsoft Foundry Models é o provedor padrão; Microsoft Foundry Local é o provedor opcional local.

Este exemplo usava anteriormente GitHub Models, que foi descontinuado em julho de 2026.

## Pré-requisitos

Instale Node.js 22 LTS, npm e Visual Studio Code 1.102 ou posterior com acesso GitHub Copilot Chat. Os SDKs fixados exigem Node.js 22, incluindo no host da extensão. O comando `/help` usa um modelo Copilot; os comandos `/gen` e `/image` usam o provedor Foundry selecionado.

Para inferência na nuvem, você precisa de uma assinatura Azure, um recurso e projeto Foundry, implantações de modelo de texto e visão compatíveis, Azure CLI e acesso **Cognitive Services OpenAI User** no recurso. Siga o [setup compartilhado do Foundry](../../../../README-foundry.md) para implantação, RBAC, autenticação Entra ID, mapeamentos de modelo, instalação local, hardware e instruções Codespaces.

## Configurar e executar

1. No terminal, abra esta pasta do seu checkout:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Edite `.env` com seu endpoint de recurso e nomes de implantação. Mantenha `MODEL_PROVIDER=foundry` e `FOUNDRY_AUTH=entra`. Autentique-se com `az login` neste ambiente. O depurador lê `.env`; as chaves não são armazenadas nas configurações VS Code. O endpoint v1 não requer configuração de versão da API datada.
3. Abra esta pasta no VS Code. Execute `npm run compile`, depois pressione **F5** para abrir o Extension Development Host.
4. Na nova janela, abra Copilot Chat e experimente `@phicoding /help`, `@phicoding /gen Write a Python sorting function` e `@phicoding /image https://YOUR-HOST/chart.png`. Use uma URL PNG ou JPG acessível contendo dados de amostra não sensíveis.

Para autenticação por chave somente quando necessário, defina explicitamente `FOUNDRY_AUTH=api-key` e `FOUNDRY_API_KEY` no seu `.env` ignorado. Nunca faça commit desse arquivo.

## Use Foundry Local

Instale o CLI e inspecione o catálogo como descrito no [setup local](../../../../README-foundry.md#configure-a-inferência-local). Execute `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` e `foundry model list --loaded --verbose`. Atualize `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Substitua `PORT` e o ID do modelo pela saída do CLI, então reinicie o Extension Development Host. Phi-4-mini é somente texto. Para `/image`, carregue um modelo cujo output `foundry model info` confirme suporte à visão, por exemplo, `qwen3.5-9b` onde disponível, e defina `FOUNDRY_LOCAL_VISION_MODEL` para seu ID completo carregado. Sem isso, o comando indica configuração ausente em vez de enviar imagens para um modelo de texto ou para a nuvem.

## Verifique o exemplo

```powershell
npm run test:unit
npm run lint
npm run package
```

Os testes unitários exercitam a fábrica e os três manipuladores de comando com um endpoint HTTP local simulado e uma API VS Code simulada. Eles não confirmam inferência real de modelo ou uma sessão Copilot real. Execute manualmente os três comandos acima nas suas implantações e modelos locais para verificar a saída gerada. `/gen` e `/image` retornam código; não executam funções geradas.

[CAPTURA DE TELA NECESSÁRIA: configuração Foundry autenticada pelo Entra e saída do /gen.]

[CAPTURA DE TELA NECESSÁRIA: configuração do modelo de visão Foundry Local e saída /image.]

## Implementação e referências

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) mantém os comandos e prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centraliza a seleção do provedor, credenciais e nomes de modelo. As antigas configurações de token foram removidas.

Veja o [guia de migração SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referência de autenticação v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [referência do CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) e [API de chat VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->