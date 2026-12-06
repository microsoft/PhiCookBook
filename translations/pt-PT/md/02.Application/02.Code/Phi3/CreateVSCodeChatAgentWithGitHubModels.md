# Criar um agente Visual Studio Code Copilot Chat com Phi e Microsoft Foundry

Expanda o Copilot Chat com `@phicoding`, um participante que gera código a partir de um prompt em linguagem natural ou uma imagem de gráfico. Use os Modelos Microsoft Foundry para inferência na cloud, ou Microsoft Foundry Local para inferência no dispositivo.

Este exemplo utilizava anteriormente os Modelos GitHub, que foram descontinuados em julho de 2026.

## Explorar os comandos

| Comando | Comportamento |
|---|---|
| `@phicoding /help` | Introduz o assistente através da API de modelo de linguagem do VS Code Copilot. Requer acesso ao Copilot. |
| `@phicoding /gen <prompt>` | Gera código usando o modelo de texto configurado. |
| `@phicoding /image <url>` | Gera código para recriar gráficos usando um modelo com capacidades de visão e uma URL PNG ou JPG. |

O registo do participante, os prompts e os parâmetros de geração permanecem em [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Estes comandos devolvem texto gerado, não chamadas de ferramentas executáveis. Reveja o código gerado antes de o executar.

## Configurar os modelos

Siga o [configuração do Foundry e mapeamentos de modelos](../../../../code/README-foundry.md). Os pré-requisitos na cloud são uma subscrição Azure, um recurso e projeto Foundry, implementações compatíveis de modelos de texto e imagem, e acesso **Cognitive Services OpenAI User** no recurso para o endpoint OpenAI v1. Inicie sessão com `az login`. Entra ID é o padrão; uma chave API é uma alternativa explícita.

O antigo modelo `Phi-3.5-mini-instruct` corresponde a uma implementação de texto como `Phi-4-mini-instruct`. O antigo `Phi-3.5-vision-instruct` corresponde a uma implementação com suporte para imagens como `Phi-4-multimodal-instruct`. Verifique a disponibilidade regional e o suporte ao endpoint v1 para a implementação escolhida; o valor configurado é o nome da implementação, não um ID de modelo com prefixo de fornecedor.

Para uso local, instale o Foundry Local e consulte o seu catálogo. Comece com `foundry model load phi-4-mini` para texto. Para imagens, escolha um modelo que anuncie explicitamente suporte a visão, como `qwen3.5-9b` onde disponível. Os requisitos de hardware e de download são descritos na configuração partilhada; não substitua um modelo só de texto por `/image`.

## Executar a extensão

1. Clone este repositório e abra [a pasta da extensão](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) no Visual Studio Code.
2. Instale o Node.js 22 LTS e npm. Na pasta da extensão, execute `npm ci`.
3. Copie `.env.sample` para `.env`. Defina `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` e `FOUNDRY_VISION_DEPLOYMENT`, ou selecione `MODEL_PROVIDER=foundry-local` e configure o endpoint local e os IDs de modelo carregados completos.
4. Execute `npm run compile`, depois pressione **F5**. No Extension Development Host, abra o Copilot Chat e teste os três comandos acima.

O [README do exemplo](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) contém passos completos de configuração e validação. O debugger lê o `.env` ignorado; segredos não devem mais ficar nas definições do VS Code.

## Compreender o cliente

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) é a única fábrica de fornecedores. Usa o SDK OpenAI e `DefaultAzureCredential` com um fornecedor de tokens atualizáveis para inferência na cloud. A inferência local usa um endpoint OpenAI compatível em loopback, sem credenciais cloud. A fábrica rejeita definições em falta e nunca muda silenciosamente entre fornecedores.

O endpoint cloud v1 termina em `/openai/v1/`; o parâmetro `api-version` desatualizado não é necessário. Veja o [guia oficial de migração](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) e a [referência de autenticação v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Experimente as demonstrações Python relacionadas:

- [Gerar código a partir de um prompt](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Gerar código a partir de uma imagem de gráfico](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Capturas de ecrã e referências

As capturas de ecrã do antigo fornecedor já não descrevem a configuração e não são apresentadas aqui.

[CAPTURA DE ECRÃ NECESSÁRIA: endpoint da implementação Foundry e configuração da extensão autenticada com Entra.]

[CAPTURA DE ECRÃ NECESSÁRIA: @phicoding /help e /gen no Extension Development Host.]

[CAPTURA DE ECRÃ NECESSÁRIA: @phicoding /image usando um modelo Foundry Local com suporte a visão.]

- [Referência CLI do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Criar uma extensão VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API de Chat do VS Code](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->