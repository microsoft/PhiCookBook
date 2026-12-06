# Crie um agente Visual Studio Code Copilot Chat com Phi e Microsoft Foundry

Estenda o Copilot Chat com `@phicoding`, um participante que gera código a partir de um prompt em linguagem natural ou uma imagem de gráfico. Use os Modelos Microsoft Foundry para inferência na nuvem ou Microsoft Foundry Local para inferência local no dispositivo.

Este exemplo usava anteriormente os Modelos GitHub, que foram descontinuados em julho de 2026.

## Explore os comandos

| Comando | Comportamento |
|---|---|
| `@phicoding /help` | Apresenta o assistente através da API de modelo de linguagem do VS Code Copilot. Requer acesso ao Copilot. |
| `@phicoding /gen <prompt>` | Gera código usando o modelo de texto configurado. |
| `@phicoding /image <url>` | Gera código para recriar gráficos usando um modelo com capacidade de visão e uma URL PNG ou JPG. |

O registro do participante, prompts e parâmetros de geração permanecem em [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Esses comandos retornam texto gerado e não chamadas de ferramenta executáveis. Revise o código gerado antes de executá-lo.

## Configure os modelos

Siga as [configurações do Foundry e mapeamentos de modelos](../../../../code/README-foundry.md). Os pré-requisitos para a nuvem são uma assinatura Azure, um recurso e projeto Foundry, implantações compatíveis de modelos de texto e imagem, e acesso **Cognitive Services OpenAI User** no recurso para o endpoint OpenAI v1. Faça login com `az login`. O Entra ID é o padrão; uma chave de API é um recurso opcional explícito.

O antigo modelo `Phi-3.5-mini-instruct` é mapeado para uma implantação de texto, como `Phi-4-mini-instruct`. O antigo `Phi-3.5-vision-instruct` é mapeado para uma implantação com capacidade de imagem, como `Phi-4-multimodal-instruct`. Verifique a disponibilidade regional e o suporte ao endpoint v1 para a implantação selecionada; o valor configurado é o nome da implantação, não um ID de modelo prefixado pelo provedor.

Para uso local, instale o Foundry Local e verifique seu catálogo. Comece com `foundry model load phi-4-mini` para texto. Para imagens, selecione um modelo que anuncie suporte de visão explicitamente, como `qwen3.5-9b` onde disponível. Os requisitos de hardware e download estão descritos na configuração compartilhada; não substitua um modelo apenas de texto por `/image`.

## Execute a extensão

1. Clone este repositório e abra [a pasta da extensão](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) no Visual Studio Code.
2. Instale Node.js 22 LTS e npm. Na pasta da extensão, execute `npm ci`.
3. Copie `.env.sample` para `.env`. Defina `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` e `FOUNDRY_VISION_DEPLOYMENT`, ou selecione `MODEL_PROVIDER=foundry-local` e configure o endpoint local e os IDs completos dos modelos carregados.
4. Execute `npm run compile`, depois pressione **F5**. No Host de Desenvolvimento de Extensão, abra o Copilot Chat e tente os três comandos acima.

O [README do exemplo](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) contém passos completos de configuração e validação. O depurador lê os `.env` ignorados; segredos não pertencem mais às configurações do VS Code.

## Entenda o cliente

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) é a fábrica única de provedores. Ele usa o SDK OpenAI e `DefaultAzureCredential` com um provedor de token que se atualiza para inferência na nuvem. A inferência local usa um endpoint OpenAI compatível em loopback e nenhuma credencial de nuvem. A fábrica rejeita configurações ausentes e nunca faz fallback silencioso entre provedores.

O endpoint de nuvem v1 termina em `/openai/v1/`; um parâmetro `api-version` desatualizado não é necessário. Consulte o [guia oficial de migração](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) e a [referência de autenticação v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Experimente as demonstrações Python relacionadas:

- [Gerar código a partir de um prompt](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Gerar código a partir de uma imagem de gráfico](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Capturas de tela e referências

As capturas de tela do provedor antigo não descrevem mais a configuração e não são exibidas aqui.

[CAPTURA DE TELA NECESSÁRIA: endpoint da implantação Foundry e configuração da extensão autenticada pelo Entra.]

[CAPTURA DE TELA NECESSÁRIA: @phicoding /help e /gen no Host de Desenvolvimento de Extensão.]

[CAPTURA DE TELA NECESSÁRIA: @phicoding /image usando um modelo Foundry Local com capacidade de visão.]

- [Referência do CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Crie uma extensão VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API do VS Code Chat](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->