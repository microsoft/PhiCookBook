# Execute as amostras Phi migradas com Microsoft Foundry

Essas amostras usam o SDK OpenAI com os Modelos Microsoft Foundry por padrão, ou Microsoft Foundry Local no seu dispositivo. Esta coleção de amostras usava anteriormente Modelos do GitHub, que foram descontinuados em julho de 2026.

## Configure a inferência na nuvem

1. Use uma assinatura Azure e crie um recurso e projeto em [Microsoft Foundry](https://ai.azure.com). Siga [Implantar Modelos Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) para implantar um modelo de chat. Implante também um modelo com capacidade de imagem para os exemplos de visão.
2. Peça ao administrador do recurso para conceder sua identidade **Cognitive Services OpenAI User** no recurso para o endpoint OpenAI v1, conforme descrito em [pré-requisitos v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Acesso ao projeto sozinho não é suficiente para inferência em nível de recurso.
3. Instale o [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) e faça login com `az login`. Selecione a assinatura que contém seu recurso com `az account set --subscription <subscription-id>`.
4. Copie o endpoint compatível com OpenAI do recurso a partir dos detalhes da implantação. Use `https://<resource>.openai.azure.com/openai/v1/` ou `https://<resource>.services.ai.azure.com/openai/v1/`, não uma URL do projeto ou um endpoint de inferência legado.
5. No terminal que iniciará seu servidor de notebook ou VS Code, defina as seguintes variáveis. Substitua os espaços reservados pelos nomes do seu recurso e implantação.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

No bash, use `export NAME="value"` para as mesmas variáveis. Os auxiliares usam `DefaultAzureCredential` e um provedor de token de atualização com `https://ai.azure.com/.default`. A [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) incorpora sua versão na URL: nenhum parâmetro de consulta `api-version` datado é necessário.

Se seu ambiente exigir uma chave, defina explicitamente `FOUNDRY_AUTH=api-key` e forneça `FOUNDRY_API_KEY` pelo ambiente do processo ou um cofre de segredos. Uma chave presente nunca substitui Entra ID automaticamente. Não coloque chaves nas configurações do VS Code, notebooks, células de saída ou controle de código-fonte. O [modelo de ambiente](../../../code/.env.sample) contém apenas espaços reservados; Python lê variáveis do processo, não arquivos `.env` automaticamente.

## Escolha o modelo equivalente

Os nomes de implantação são nomes que você escolhe, não IDs de catálogo. A disponibilidade e tipos de implantação variam por região; verifique se a implantação selecionada expõe a API de Conclusões de Chat v1 antes de executar uma amostra.

| Modelo anterior | Implantação na nuvem para configurar | Escolha local |
|---|---|---|
| `Phi-3.5-mini-instruct` | Uma implantação de `Phi-4-mini-instruct`, ou equivalente chat de texto suportado | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Uma implantação de `Phi-4-multimodal-instruct`, ou equivalente de entrada de imagem suportado | Um modelo de visão configurado explicitamente, como `qwen3.5-9b` se listado com suporte à visão |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Uma implantação do modelo de raciocínio correspondente | Um modelo de raciocínio de catálogo; `phi-4-mini` é apenas uma base instruct, não substituição equivalente a raciocínio |

O [catálogo de modelos Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) documenta as capacidades de entrada Phi. Modelos apenas de texto não podem substituir modelos de visão. A amostra Copilot não tem ferramentas de chamada de função: `/gen` e `/image` enviam solicitações de chat, enquanto `/help` continua a usar a API do modelo de linguagem do Copilot no VS Code.

> [!IMPORTANT]
> Verifique o [cronograma de descontinuação dos modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) antes de fornecer um workshop. Conforme verificado em 4 de dezembro de 2026, as ofertas Phi-4 na nuvem listadas estão programadas para serem desativadas em 17 de janeiro de 2027. Estas correspondências descrevem capacidades atuais, não disponibilidade indefinida. A substituição sugerida Managed Compute não é um endpoint recurso-v1 plug-and-play para esta fábrica. Selecione uma implantação na nuvem disponível e compatível ou use Foundry Local, e revalide as capacidades do modelo antes do workshop.

## Configure a inferência local

Siga a [referência Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). No Windows, instale com `winget install Microsoft.FoundryLocal`, depois reabra seu terminal. No macOS Apple Silicon, use `brew tap microsoft/foundrylocal` seguido de `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternativamente, `foundry run phi-4-mini` baixa e inicia um chat interativo. A CLI atual usa `foundry model load` para inferência do servidor; não existe comando `foundry model run`. Copie a URL pública da API e o ID completo do modelo carregado, incluindo qualquer sufixo de versão, em vez de passar o alias para o SDK OpenAI.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

O endpoint deve ser HTTP de loopback. Requisições locais usam uma chave SDK fictícia e nunca enviam credenciais da nuvem ou fazem fallback silencioso para a nuvem. Não é necessária uma assinatura Azure para inferência local do modelo.

Para `/image` ou notebook de visão, primeiro inspecione `foundry model info qwen3.5-9b`. Se o catálogo reportar suporte à visão e seu hardware puder carregá-lo, execute `foundry model load qwen3.5-9b` e defina `FOUNDRY_LOCAL_VISION_MODEL` para seu ID completo carregado. Sem esta variável, requisições de imagem falham com erro de configuração. Um modelo Phi só de texto não substitui compreensão de imagem.

### Hardware

Use um dispositivo Windows x64/Arm64 ou macOS Apple Silicon suportado. Uma variante de CPU compatível não requer GPU ou NPU dedicada; veja [pré-requisitos Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Para este workshop, planeje **16 GB de RAM do sistema** e espaço em disco suficiente para o modelo e runtime selecionados. Esta é uma recomendação de amostra, não mínimo certificado pelo fabricante. O catálogo inspecionado lista um download Phi-4-mini CPU de cerca de 4,8 GB e um download Qwen3.5-9B CUDA de cerca de 7 GB. Para um teste inicial de texto menor, a variante `qwen2.5-0.5b-instruct-generic-cpu:4` tem cerca de 822 MB e evita dependências de driver GPU; não é equivalente Phi ou de qualidade de raciocínio. O tamanho do download não é o pico de RAM ou VRAM: comprimento do contexto, entradas de imagem e provedor de execução adicionam sobrecarga. As páginas oficiais não especificam mínimo universal por modelo; inspecione `foundry model info <alias>` e verifique a carga no hardware alvo.

A variante Qwen3.5-9B CUDA carregou na máquina de validação, mas a inferência falhou com erro cuDNN Flash Attention. Uma alternativa menor, aproximadamente 1 GB `qwen3.5-0.8b-generic-cpu:3`, retornou texto mas indicou que nenhuma imagem foi fornecida, com dados de imagem embutidos e solicitação image-URL da extensão. Nenhum dos caminhos de visão passou no runtime Foundry Local instalado. Use uma implantação na nuvem com capacidade de imagem verificada para a demonstração de visão até validar a compreensão local de imagens no runtime alvo. Um carregamento de modelo bem-sucedido ou resposta HTTP 200 não prova compreensão de imagem.

## Execute os notebooks Python

A partir da raiz do repositório, crie um ambiente virtual Python 3.12 ou posterior, depois instale as dependências de inferência fixadas:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

No macOS ou Linux, ative com `source .venv/bin/activate`. Defina as variáveis do provedor antes de iniciar o servidor de notebook. Abra o notebook desta verificação e selecione o kernel deste ambiente. Cada notebook migrado localiza [foundry_client.py](../../../code/foundry_client.py) a partir do diretório atual, que deve estar dentro da verificação. Execute as células na ordem. Pacotes fixados adicionais são instalados pela célula de configuração do notebook quando necessário.

Revise o código gerado antes de executá-lo, especialmente a célula `exec` da demonstração de visão. Ela não é isolada.

Para executar a fábrica offline e verificações de regressão RAG a partir da raiz do repositório:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Essas verificações usam mocks para inferência na nuvem e pesquisa. Elas não substituem uma implantação ao vivo ou demonstração de índice.

## Codespaces e integração contínua

O devcontainer do repositório fornece Python, não todas as ferramentas de desenvolvimento de extensão. Para a amostra TypeScript, instale Node.js 22 LTS e o Azure CLI no ambiente de desenvolvimento primeiro. Faça login com `az login` dentro do Codespaces, e configure as mesmas variáveis de endpoint e implantação não secretas. Inferência na nuvem gera cobranças Azure; Codespaces não fornece inferência gratuita de modelos.

Foundry Local roda na máquina que hospeda a extensão ou kernel do notebook, não no computador do navegador. Não aponte o `localhost` de um Codespace para um modelo rodando no seu laptop. Use um sistema operacional local suportado para o caminho no dispositivo.

Nenhum fluxo de trabalho de amostra requer segredo do modelo. Para testes na nuvem não assistidos, use uma identidade de carga de trabalho federada com RBAC e configuração de ambiente apropriados; não introduza um token de acesso pessoal. Separe testes offline de testes ao vivo cobrados e opt-in.

## Referências oficiais da API

| Item | Referência verificada |
|---|---|
| Migração do SDK OpenAI, pacotes Python e JavaScript | [Guia de migração](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, versionamento, escopo de token e RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Nomes de implantação Phi e consumo resource-v1 | [Implantar modelos com Azure CLI ou Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Ciclo de vida da oferta atual na nuvem | [Cronograma de descontinuação de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` e cliente JavaScript | [Línguas suportadas](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Instalação `foundry`, carregamento do modelo, IDs e API local | [Referência CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Fábrica de clientes Python e verificações focadas | [Implementação](../../../code/foundry_client.py), [testes](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->