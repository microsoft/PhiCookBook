# AGENTS.md

## Visão geral do projeto

PhiCookBook é um repositório abrangente de receitas que contém exemplos práticos, tutoriais e documentação para trabalhar com a família Phi de Small Language Models (SLMs) da Microsoft. O repositório demonstra vários casos de utilização, incluindo inferência, ajuste fino, quantização, implementações de RAG e aplicações multimodais em diferentes plataformas e frameworks.

**Tecnologias principais:**
- **Linguagens:** Python, C#/.NET, JavaScript/Node.js
- **Frameworks:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Plataformas:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Tipos de modelos:** Phi-3, Phi-3.5, Phi-4 (variantes de texto, visão, multimodais e de raciocínio)

**Estrutura do repositório:**
- `/code/` - Exemplos de código funcional e implementações de exemplo
- `/md/` - Documentação detalhada, tutoriais e guias práticos  
- `/translations/` - Traduções em vários idiomas (mais de 50 idiomas através de um fluxo de trabalho automatizado)
- `/.devcontainer/` - Configuração do contentor de desenvolvimento (Python 3.12 com Ollama)

## Configuração do ambiente de desenvolvimento

### Utilizar GitHub Codespaces ou Dev Containers (recomendado)

1. Abrir no GitHub Codespaces (mais rápido):
   - Clicar no emblema "Open in GitHub Codespaces" no README
   - O contentor é configurado automaticamente com Python 3.12 e Ollama com Phi-3

2. Abrir no VS Code Dev Containers:
   - Utilizar o emblema "Open in Dev Containers" do README
   - O contentor requer um mínimo de 16 GB de memória no anfitrião

### Configuração local

**Pré-requisitos:**
- Python 3.12 ou posterior
- SDK .NET 8.0 (para exemplos em C#)
- Node.js 18+ e npm (para exemplos em JavaScript)
- Recomenda-se um mínimo de 16 GB de RAM

**Instalação:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Para exemplos em Python:**
Navegue até aos diretórios dos exemplos específicos e instale as dependências:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Para exemplos em .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Para exemplos em JavaScript/Web:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organização do repositório

### Exemplos de código (`/code/`)

- **01.Introduce/** - Introduções básicas e exemplos para começar
- **03.Finetuning/** and **04.Finetuning/** - Exemplos de ajuste fino com vários métodos
- **03.Inference/** - Exemplos de inferência em diferentes tipos de hardware (AIPC, MLX)
- **06.E2E/** - Exemplos de aplicações de ponta a ponta
- **07.Lab/** - Implementações laboratoriais/experimentais
- **08.RAG/** - Exemplos de geração aumentada por recuperação
- **09.UpdateSamples/** - Exemplos atualizados mais recentes

### Documentação (`/md/`)

- **01.Introduction/** - Guias introdutórios, configuração do ambiente, guias de plataformas
- **02.Application/** - Exemplos de aplicações organizados por tipo (texto, código, visão, áudio, etc.)
- **02.QuickStart/** - Guias de início rápido para Microsoft Foundry e o SDK do OpenAI (`GitHubModel_QuickStart.md` foi migrado após a descontinuação do GitHub Models)
- **03.FineTuning/** - Documentação e tutoriais sobre ajuste fino
- **04.HOL/** - Laboratórios práticos (inclui exemplos em .NET)

### Formatos de ficheiro

- **Notebooks Jupyter (`.ipynb`)** - Tutoriais interativos em Python assinalados com 📓 no README
- **Scripts Python (`.py`)** - Exemplos autónomos em Python
- **Projetos C# (`.csproj`, `.sln`)** - Aplicações e exemplos .NET
- **JavaScript (`.js`, `package.json`)** - Exemplos para a Web e Node.js
- **Markdown (`.md`)** - Documentação e guias

## Trabalhar com exemplos

### Executar notebooks Jupyter

A maioria dos exemplos é fornecida como notebooks Jupyter:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Executar scripts Python

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Executar exemplos .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Ou compilar a solução completa:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Executar exemplos JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testes

Este repositório contém exemplos de código e tutoriais, em vez de um projeto de software tradicional com testes unitários. A validação é normalmente feita através de:

1. **Executar os exemplos** - Cada exemplo deve ser executado sem erros
2. **Verificar os resultados** - Confirmar que as respostas do modelo são adequadas
3. **Seguir os tutoriais** - Os guias passo a passo devem funcionar conforme documentado

**Abordagem de validação comum:**
- Testar a execução dos exemplos no ambiente de destino
- Verificar se as dependências são instaladas corretamente
- Confirmar que os modelos são transferidos/carregados com êxito
- Confirmar que o comportamento esperado corresponde à documentação

## Estilo de código e convenções

### Orientações gerais

- Os exemplos devem ser claros, ter comentários adequados e ser educativos
- Seguir as convenções específicas de cada linguagem (PEP 8 para Python, normas C# para .NET)
- Manter os exemplos focados na demonstração de capacidades específicas dos modelos Phi
- Incluir comentários que expliquem conceitos fundamentais e parâmetros específicos dos modelos

### Normas de documentação

**Formatação de URL:**
- Utilizar o formato `[text](../../url)` sem espaços adicionais
- Ligações relativas: Utilizar `./` para o diretório atual e `../` para o diretório superior
- Não utilizar localizações específicas de países nos URLs (evitar `/en-us/`, `/en/`)

**Imagens:**
- Guardar todas as imagens no diretório `/imgs/`
- Utilizar nomes descritivos com caracteres ingleses, números e hífenes
- Exemplo: `phi-3-architecture.png`

**Ficheiros Markdown:**
- Referenciar exemplos funcionais reais no diretório `/code/`
- Manter a documentação sincronizada com as alterações ao código
- Utilizar o emoji 📓 para assinalar ligações a notebooks Jupyter no README

### Organização de ficheiros

- Exemplos de código em `/code/` organizados por tópico/funcionalidade
- A documentação em `/md/` espelha a estrutura do código, quando aplicável
- Manter os ficheiros relacionados (notebooks, scripts, configurações) juntos em subdiretórios

## Orientações para pedidos de pull

### Antes de submeter

1. **Efetuar fork do repositório** para a sua conta
2. **Separar os PRs por tipo:**
   - Correções de erros num PR
   - Atualizações da documentação noutro
   - Novos exemplos em PRs separados
   - As correções de erros tipográficos podem ser combinadas

3. **Resolver conflitos de intercalação:**
   - Atualizar o seu ramo local `main` antes de fazer alterações
   - Sincronizar frequentemente com o repositório a montante

4. **PRs de tradução:**
   - Devem incluir traduções de TODOS os ficheiros da pasta
   - Manter uma estrutura consistente com a língua original

### Verificações obrigatórias

Os PRs executam automaticamente fluxos de trabalho do GitHub para validar:

1. **Validação de caminhos relativos** - Todas as ligações internas têm de funcionar
   - Testar as ligações localmente: Ctrl+clique no VS Code
   - Utilizar sugestões de caminhos do VS Code (`./` ou `../`)

2. **Verificação da localização do URL** - Os URLs da Web não podem conter localizações de países
   - Remover `/en-us/`, `/en/` ou outros códigos de idioma
   - Utilizar URLs internacionais genéricos

3. **Verificação de URLs inválidos** - Todos os URLs têm de devolver o estado 200
   - Verificar se as ligações estão acessíveis antes de submeter
   - Nota: Algumas falhas podem dever-se a restrições de rede

### Formato do título do PR

```
[component] Brief description
```

Exemplos:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Padrões comuns de desenvolvimento

### Trabalhar com modelos Phi

**Carregamento de modelos:**
- Os exemplos utilizam vários frameworks: Transformers, ONNX Runtime, MLX, OpenVINO
- Os modelos são normalmente transferidos do Hugging Face ou do Azure, ou executados localmente com o Foundry Local
- Verificar a compatibilidade do modelo com o seu hardware (CPU, GPU, NPU)

**Padrões de inferência:**
- Geração de texto: A maioria dos exemplos utiliza variantes de chat/instrução
- Visão: Phi-3-vision e Phi-4-multimodal para compreensão de imagens
- Áudio: Phi-4-multimodal suporta entradas de áudio
- Raciocínio: Variantes Phi-4-reasoning para tarefas avançadas de raciocínio

### Notas específicas das plataformas

**Microsoft Foundry:**
- Requer uma subscrição do Azure e chaves de API
- Consulte `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (descontinuado):**
- O GitHub Models foi descontinuado em 30 de julho de 2026 e o SDK beta `azure-ai-inference` em 26 de agosto de 2026; não adicione novos exemplos que os utilizem
- Utilize o SDK `openai` com um ponto de acesso do Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) ou do Foundry Local
- Consulte `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Inferência local:**
- ONNX Runtime: Inferência multiplataforma otimizada
- Ollama: Gestão simples de modelos locais (pré-configurado no contentor de desenvolvimento)
- Apple MLX: Otimizado para Apple Silicon

## Resolução de problemas

### Problemas comuns

**Problemas de memória:**
- Os modelos Phi requerem bastante RAM (especialmente as variantes de visão/multimodais)
- Utilizar modelos quantizados em ambientes com recursos limitados
- Consulte `/md/01.Introduction/04/QuantifyingPhi.md`

**Conflitos de dependências:**
- Os exemplos em Python podem ter requisitos específicos de versões
- Utilizar ambientes virtuais para cada exemplo
- Consultar os ficheiros `requirements.txt` individuais

**Falhas na transferência de modelos:**
- Os modelos de grandes dimensões podem exceder o tempo limite em ligações lentas
- Considerar a utilização de ambientes na nuvem (Codespaces, Azure)
- Verificar a cache do Hugging Face: `~/.cache/huggingface/`

**Problemas em projetos .NET:**
- Certificar-se de que o SDK .NET 8.0 está instalado
- Utilizar `dotnet restore` antes de compilar
- Alguns projetos têm configurações específicas para CUDA (Debug_Cuda)

**Exemplos JavaScript/Web:**
- Utilizar Node.js 18+ para garantir a compatibilidade
- Limpar `node_modules` e reinstalar se os problemas persistirem
- Verificar se existem problemas de compatibilidade com WebGPU na consola do browser

### Obter ajuda

- **Discord:** Junte-se ao Discord da comunidade Microsoft Foundry
- **GitHub Issues:** Comunicar erros e problemas no repositório
- **GitHub Discussions:** Fazer perguntas e partilhar conhecimentos

## Contexto adicional

### IA responsável

Toda a utilização dos modelos Phi deve seguir os princípios de IA responsável da Microsoft:
- Equidade, fiabilidade, segurança
- Privacidade e proteção  
- Inclusão, transparência, responsabilização
- Utilizar o Azure AI Content Safety em aplicações de produção
- Consulte `/md/01.Introduction/01/01.AISafety.md`

### Traduções

- Mais de 50 idiomas suportados através de uma GitHub Action automatizada
- Traduções no diretório `/translations/`
- Mantidas pelo fluxo de trabalho co-op-translator
- Não editar manualmente os ficheiros traduzidos (são gerados automaticamente)

### Contribuir

- Seguir as orientações em `CONTRIBUTING.md`
- Aceitar o Contrato de Licença de Contribuidor (CLA)
- Cumprir o Código de Conduta de Código Aberto da Microsoft
- Não incluir informações de segurança nem credenciais nos commits

### Suporte multilingue

Este é um repositório poliglota com exemplos em:
- **Python** - Fluxos de trabalho de ML/IA, notebooks Jupyter, ajuste fino
- **C#/.NET** - Aplicações empresariais, integração com ONNX Runtime
- **JavaScript** - IA baseada na Web, inferência no browser com WebGPU

Escolha a linguagem que melhor se adequa ao seu caso de utilização e destino de implementação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->