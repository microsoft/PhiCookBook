# Execute as amostras Phi migradas com Microsoft Foundry

Estas amostras usam o OpenAI SDK com Microsoft Foundry Models por padrão, ou Microsoft Foundry Local no seu dispositivo. Esta coleção de amostras utilizava anteriormente GitHub Models, descontinuado em julho de 2026.

## Configure a inferência na cloud

1. Utilize uma subscrição Azure e crie um recurso e projeto em [Microsoft Foundry](https://ai.azure.com). Siga [Implementar modelos Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) para implementar um modelo de chat. Implemente também um modelo capaz de imagens para os exemplos de visão.
2. Peça ao administrador do seu recurso para conceder à sua identidade **Cognitive Services OpenAI User** no recurso para o endpoint OpenAI v1, conforme descrito em [pré-requisitos v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). O acesso ao projeto sozinho não é suficiente para inferência ao nível do recurso.
3. Instale o [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) e inicie sessão com `az login`. Selecione a subscrição que contém o seu recurso com `az account set --subscription <subscription-id>`.
4. Copie o endpoint compatível com OpenAI do recurso a partir dos detalhes da implementação. Use `https://<resource>.openai.azure.com/openai/v1/` ou `https://<resource>.services.ai.azure.com/openai/v1/`, não uma URL de projeto nem um endpoint de inferência legado.
5. No terminal que irá iniciar o seu servidor de notebooks ou VS Code, defina as seguintes variáveis. Substitua os espaços reservados pelos nomes do seu recurso e implementação.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Em bash, use `export NAME="value"` para as mesmas variáveis. Os auxiliares usam `DefaultAzureCredential` e um fornecedor de tokens com atualização em `https://ai.azure.com/.default`. A [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) inclui a sua versão na URL: não é necessário o parâmetro de consulta datado `api-version`.

Se o seu ambiente exigir uma chave, defina explicitamente `FOUNDRY_AUTH=api-key` e forneça `FOUNDRY_API_KEY` através do ambiente de processo ou de um cofre de segredos. Uma chave presente nunca substitui automaticamente o Entra ID. Não coloque chaves nas definições do VS Code, notebooks, células de saída ou controlo de código-fonte. O [modelo de ambiente](../../../code/.env.sample) contém apenas espaços reservados; Python lê variáveis de processo, não ficheiros `.env` automaticamente.

## Escolha o modelo equivalente

Os nomes de implementação são nomes que você escolhe, não IDs de catálogo. A disponibilidade e os tipos de implementação variam por região; verifique se a implementação selecionada expõe a API v1 Chat Completions antes de executar uma amostra.

| Modelo anterior | Implementação em cloud a configurar | Opção local |
|---|---|---|
| `Phi-3.5-mini-instruct` | Uma implementação de `Phi-4-mini-instruct`, ou equivalente de chat de texto suportado | Alias de `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Uma implementação de `Phi-4-multimodal-instruct`, ou equivalente de entrada de imagem suportado | Um modelo de visão configurado explicitamente, como `qwen3.5-9b` se listado com suporte de visão |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Uma implementação do modelo de raciocínio correspondente | Um modelo de raciocínio de catálogo; `phi-4-mini` é apenas uma linha base de instrução, não um substituto equivalente a raciocínio |

O [catálogo de modelos Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) documenta as capacidades de entrada Phi. Modelos apenas de texto não podem substituir modelos de visão. A amostra Copilot não tem ferramentas de chamada de função: `/gen` e `/image` enviam pedidos de chat, enquanto `/help` continua a usar a API de modelo de linguagem Copilot para VS Code.

> [!IMPORTANT]
> Consulte o [cronograma de descontinuação dos modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) antes de preparar um workshop. Conforme verificado a 4 dezembro 2026, as ofertas cloud Listei Phi-4 estão programadas para serem descontinuadas a 17 janeiro 2027. Estes mapas descrevem capacidades atuais, não disponibilidade indefinida. A substituição sugerida Managed Compute não é um endpoint resource-v1 plug-and-play para esta factory. Selecione uma implementação cloud compatível e disponível ou use Foundry Local, e revalide as capacidades do modelo antes do workshop.

## Configure a inferência local

Siga a [referência da CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). No Windows, instale com `winget install Microsoft.FoundryLocal` e reabra o terminal. No macOS Apple Silicon, use `brew tap microsoft/foundrylocal` seguido de `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternativamente, `foundry run phi-4-mini` descarrega e inicia um chat interativo. A CLI atual usa `foundry model load` para inferência no servidor; não existe o comando `foundry model run`. Copie a URL pública da API e o ID completo do modelo carregado, incluindo quaisquer sufixos de versão, em vez de passar o alias para o OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

O endpoint deve ser HTTP loopback. Pedidos locais usam uma chave SDK fictícia e nunca enviam credenciais da cloud nem efetuam fallback silencioso para a cloud. Não é necessária uma subscrição Azure para inferência local do modelo.

Para `/image` ou um notebook de visão, primeiro inspeccione `foundry model info qwen3.5-9b`. Se o catálogo indicar suporte de visão e o seu hardware puder carregá-lo, execute `foundry model load qwen3.5-9b` e defina `FOUNDRY_LOCAL_VISION_MODEL` para o seu ID completo carregado. Sem esta variável, pedidos de imagem falham com erro de configuração. Um modelo Phi apenas de texto não substitui compreensão de imagem.

### Hardware

Use um dispositivo Windows x64/Arm64 ou macOS Apple Silicon suportado. Uma variante de CPU compatível não exige GPU ou NPU dedicada; consulte [pré-requisitos Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Para este workshop, planeie **16 GB de RAM do sistema** e espaço livre suficiente em disco para o modelo e runtime selecionados. Esta é uma recomendação de amostra, não um mínimo certificado pelo fabricante. O catálogo inspecionado lista um download de CPU Phi-4-mini cerca de 4,8 GB e Qwen3.5-9B CUDA cerca de 7 GB. Para um teste rápido apenas de texto, a variante `qwen2.5-0.5b-instruct-generic-cpu:4` tem cerca de 822 MB e evita dependências de driver GPU; não é equivalente a Phi ou qualidade de raciocínio. O tamanho do download não é o pico de RAM ou VRAM: comprimento do contexto, entradas de imagem e fornecedor de execução adicionam overhead. As páginas oficiais não especificam um mínimo universal por modelo; inspecione `foundry model info <alias>` e verifique a carga no hardware alvo.

A variante Qwen3.5-9B CUDA carregou na máquina de validação mas a inferência falhou com erro cuDNN Flash Attention. Uma alternativa `qwen3.5-0.8b-generic-cpu:3` menor, cerca de 1 GB, retornou texto mas indicou que não foi fornecida imagem, com dados inline de imagem e pedido de URL de imagem da extensão. Nenhum dos caminhos de visão passou no runtime Foundry Local instalado. Use para demonstração de visão uma implementação cloud verificada até validar a compreensão local da imagem no runtime alvo. Sucesso na carga do modelo ou resposta HTTP 200 não provam compreensão de imagem.

## Execute os notebooks Python

A partir da raiz do repositório, crie um ambiente virtual Python 3.12 ou superior e depois instale as dependências de inferência fixas:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

No macOS ou Linux, ative com `source .venv/bin/activate`. Defina as variáveis do fornecedor antes de iniciar o servidor de notebooks. Abra o notebook a partir deste checkout e selecione o kernel deste ambiente. Cada notebook migrado localiza [foundry_client.py](../../../code/foundry_client.py) a partir do diretório atual de trabalho, que deve estar dentro do checkout. Execute as células por ordem. Pacotes adicionais fixos são instalados pela célula de configuração do notebook, quando necessário.

Revise o código gerado antes de executar, especialmente a célula `exec` da demonstração de visão. Não está sandboxed.

Para executar a factory offline e os testes de regressão RAG a partir da raiz do repositório:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Estes testes usam mocks para inferência cloud e pesquisa. Não substituem uma implementação em produção nem uma caminhada pelo índice.

## Codespaces e integração contínua

O devcontainer do repositório fornece Python, não todas as ferramentas de desenvolvimento de extensão. Para a amostra TypeScript, instale Node.js 22 LTS e o Azure CLI no ambiente de desenvolvimento primeiro. Inicie sessão com `az login` dentro do Codespaces e configure as mesmas variáveis de endpoint e implementação não secretas. Inferência cloud incorre em custos Azure; Codespaces não fornece acesso gratuito a modelos.

Foundry Local executa na máquina que hospeda a extensão ou kernel do notebook, não no computador do seu browser. Não aponte o `localhost` de um Codespace para um modelo a executar no seu portátil. Use um SO local suportado para a via on-device.

Nenhum fluxo de trabalho de amostra exige segredo de modelo. Para testes cloud não assistidos, use uma identidade de workload federada com RBAC e configuração de ambiente apropriados; não introduza um token pessoal de acesso. Separe testes offline de testes ao vivo cobrados opt-in.

## Referências oficiais da API

| Item | Referência verificada |
|---|---|
| Migração do OpenAI SDK, pacotes Python e JavaScript | [Guia de migração](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, versionamento, escopo de token e RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Nomes de implementação Phi e consumo resource-v1 | [Implementar modelos com Azure CLI ou Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Ciclo de vida da oferta cloud atual | [Cronograma de descontinuação dos modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` e cliente JavaScript | [Línguas suportadas](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Instalação `foundry`, carregamento de modelo, IDs e API local | [Referência CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Fábrica do cliente Python e testes focados | [Implementação](../../../code/foundry_client.py), [testes](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->