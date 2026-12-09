# AGENTS.md

## Visão geral do projeto

PhiCookBook é um repositório abrangente de receitas que contém exemplos práticos, tutoriais e documentação para trabalhar com a família Phi de Small Language Models (SLMs) da Microsoft. O repositório demonstra vários casos de uso, incluindo inferência, ajuste fino, quantização, implementações de RAG e aplicações multimodais em diferentes plataformas e frameworks.

**Principais tecnologias:**
- **Linguagens:** Python, C#/.NET, JavaScript/Node.js
- **Frameworks:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Plataformas:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Tipos de modelo:** Phi-3, Phi-3.5, Phi-4 (variantes de texto, visão, multimodais e de raciocínio)

**Estrutura do repositório:**
- `/code/` - Exemplos de código funcionais e implementações de amostra
- `/md/` - Documentação detalhada, tutoriais e guias práticos  
- `/translations/` - Traduções em vários idiomas (mais de 50 idiomas por meio de fluxo de trabalho automatizado)
- `/.devcontainer/` - Configuração do contêiner de desenvolvimento (Python 3.12 com Ollama)

## Configuração do ambiente de desenvolvimento

### Usando GitHub Codespaces ou Dev Containers (recomendado)

1. Abrir no GitHub Codespaces (mais rápido):
   - Clique no selo "Open in GitHub Codespaces" no README
   - O contêiner é configurado automaticamente com Python 3.12 e Ollama com Phi-3

2. Abrir no VS Code Dev Containers:
   - Use o selo "Open in Dev Containers" do README
   - O contêiner requer no mínimo 16 GB de memória no host

### Configuração local

**Pré-requisitos:**
- Python 3.12 ou posterior
- SDK do .NET 8.0 (para exemplos em C#)
- Node.js 18+ e npm (para exemplos em JavaScript)
- Recomendável no mínimo 16 GB de RAM

**Instalação:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Para exemplos em Python:**
Navegue até os diretórios dos exemplos específicos e instale as dependências:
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
- **03.Finetuning/** e **04.Finetuning/** - Exemplos de ajuste fino com vários métodos
- **03.Inference/** - Exemplos de inferência em diferentes hardwares (AIPC, MLX)
- **06.E2E/** - Exemplos de aplicações de ponta a ponta
- **07.Lab/** - Implementações de laboratório/experimentais
- **08.RAG/** - Exemplos de geração aumentada por recuperação
- **09.UpdateSamples/** - Exemplos atualizados mais recentes

### Documentação (`/md/`)

- **01.Introduction/** - Guias introdutórios, configuração do ambiente e guias de plataforma
- **02.Application/** - Exemplos de aplicações organizados por tipo (Texto, Código, Visão, Áudio etc.)
- **02.QuickStart/** - Guias de início rápido para Microsoft Foundry e o OpenAI SDK (`GitHubModel_QuickStart.md` foi migrado após a descontinuação do GitHub Models)
- **03.FineTuning/** - Documentação e tutoriais de ajuste fino
- **04.HOL/** - Laboratórios práticos (inclui exemplos em .NET)

### Formatos de arquivo

- **Notebooks Jupyter (`.ipynb`)** - Tutoriais interativos em Python marcados com 📓 no README
- **Scripts Python (`.py`)** - Exemplos independentes em Python
- **Projetos C# (`.csproj`, `.sln`)** - Aplicativos e exemplos em .NET
- **JavaScript (`.js`, `package.json`)** - Exemplos para Web e Node.js
- **Markdown (`.md`)** - Documentação e guias

## Trabalhando com exemplos

### Executando notebooks Jupyter

A maioria dos exemplos é fornecida como notebooks Jupyter:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Executando scripts Python

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Executando exemplos em .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Ou compile a solução inteira:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Executando exemplos em JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testes

Este repositório contém exemplos de código e tutoriais, e não um projeto de software tradicional com testes unitários. A validação geralmente é feita por meio de:

1. **Executar os exemplos** - Cada exemplo deve ser executado sem erros
2. **Verificar as saídas** - Confira se as respostas do modelo são adequadas
3. **Seguir os tutoriais** - Os guias passo a passo devem funcionar conforme documentado

**Abordagem comum de validação:**
- Teste a execução do exemplo no ambiente de destino
- Verifique se as dependências são instaladas corretamente
- Confira se os modelos são baixados/carregados com sucesso
- Confirme se o comportamento esperado corresponde à documentação

## Estilo e convenções de código

### Diretrizes gerais

- Os exemplos devem ser claros, bem comentados e educativos
- Siga as convenções específicas de cada linguagem (PEP 8 para Python, padrões de C# para .NET)
- Mantenha os exemplos focados em demonstrar recursos específicos dos modelos Phi
- Inclua comentários que expliquem os principais conceitos e parâmetros específicos dos modelos

### Padrões de documentação

**Formatação de URL:**
- Use o formato `[text](../../url)` sem espaços extras
- Links relativos: use `./` para o diretório atual, `../` para o diretório pai
- Não use localidades específicas de países em URLs (evite `/en-us/`, `/en/`)

**Imagens:**
- Armazene todas as imagens no diretório `/imgs/`
- Use nomes descritivos com caracteres do alfabeto inglês, números e hífens
- Exemplo: `phi-3-architecture.png`

**Arquivos Markdown:**
- Faça referência a exemplos funcionais reais no diretório `/code/`
- Mantenha a documentação sincronizada com as alterações no código
- Use o emoji 📓 para marcar links de notebooks Jupyter no README

### Organização de arquivos

- Exemplos de código em `/code/` organizados por tópico/recurso
- A documentação em `/md/` espelha a estrutura do código quando aplicável
- Mantenha os arquivos relacionados (notebooks, scripts, configurações) juntos em subdiretórios

## Diretrizes para pull requests

### Antes de enviar

1. **Faça um fork do repositório** para sua conta
2. **Separe os PRs por tipo:**
   - Correções de bugs em um PR
   - Atualizações de documentação em outro
   - Novos exemplos em PRs separados
   - Correções de erros de digitação podem ser combinadas

3. **Resolva conflitos de mesclagem:**
   - Atualize sua branch local `main` antes de fazer alterações
   - Sincronize frequentemente com o repositório upstream

4. **PRs de tradução:**
   - Devem incluir traduções de TODOS os arquivos da pasta
   - Mantenha uma estrutura consistente com a do idioma original

### Verificações obrigatórias

Os PRs executam automaticamente fluxos de trabalho do GitHub para validar:

1. **Validação de caminhos relativos** - Todos os links internos devem funcionar
   - Teste os links localmente: Ctrl+clique no VS Code
   - Use as sugestões de caminhos do VS Code (`./` ou `../`)

2. **Verificação de localidade da URL** - URLs da Web não devem conter localidades de países
   - Remova `/en-us/`, `/en/` ou outros códigos de idioma
   - Use URLs internacionais genéricas

3. **Verificação de URLs inválidas** - Todas as URLs devem retornar status 200
   - Verifique se os links estão acessíveis antes de enviar
   - Observação: algumas falhas podem ser causadas por restrições de rede

### Formato do título do PR

```
[component] Brief description
```

Exemplos:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Padrões comuns de desenvolvimento

### Trabalhando com modelos Phi

**Carregamento de modelos:**
- Os exemplos usam vários frameworks: Transformers, ONNX Runtime, MLX, OpenVINO
- Os modelos geralmente são baixados do Hugging Face ou do Azure, ou executados localmente com o Foundry Local
- Verifique a compatibilidade do modelo com seu hardware (CPU, GPU, NPU)

**Padrões de inferência:**
- Geração de texto: a maioria dos exemplos usa variantes chat/instruct
- Visão: Phi-3-vision e Phi-4-multimodal para compreensão de imagens
- Áudio: Phi-4-multimodal aceita entradas de áudio
- Raciocínio: variantes Phi-4-reasoning para tarefas avançadas de raciocínio

### Observações específicas de plataforma

**Microsoft Foundry:**
- Requer uma assinatura do Azure e chaves de API
- Consulte `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (descontinuado):**
- O GitHub Models foi descontinuado em 30 de julho de 2026, e o SDK beta `azure-ai-inference` em 26 de agosto de 2026; não adicione novos exemplos que os utilizem
- Use o SDK `openai` com um endpoint do Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) ou do Foundry Local
- Consulte `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Inferência local:**
- ONNX Runtime: inferência otimizada e multiplataforma
- Ollama: gerenciamento fácil de modelos locais (pré-configurado no contêiner de desenvolvimento)
- Apple MLX: otimizado para Apple Silicon

## Solução de problemas

### Problemas comuns

**Problemas de memória:**
- Os modelos Phi exigem uma quantidade significativa de RAM (especialmente as variantes de visão/multimodais)
- Use modelos quantizados em ambientes com recursos limitados
- Consulte `/md/01.Introduction/04/QuantifyingPhi.md`

**Conflitos de dependências:**
- Os exemplos em Python podem ter requisitos específicos de versão
- Use ambientes virtuais para cada exemplo
- Confira os arquivos `requirements.txt` individuais

**Falhas no download de modelos:**
- O download de modelos grandes pode expirar em conexões lentas
- Considere usar ambientes de nuvem (Codespaces, Azure)
- Verifique o cache do Hugging Face: `~/.cache/huggingface/`

**Problemas com projetos .NET:**
- Certifique-se de que o SDK do .NET 8.0 esteja instalado
- Use `dotnet restore` antes de compilar
- Alguns projetos têm configurações específicas para CUDA (Debug_Cuda)

**Exemplos em JavaScript/Web:**
- Use Node.js 18+ para garantir a compatibilidade
- Limpe `node_modules` e reinstale se os problemas persistirem
- Verifique o console do navegador para identificar problemas de compatibilidade com WebGPU

### Como obter ajuda

- **Discord:** Participe do Discord da comunidade Microsoft Foundry
- **GitHub Issues:** Relate bugs e problemas no repositório
- **GitHub Discussions:** Faça perguntas e compartilhe conhecimento

## Contexto adicional

### IA responsável

Todo uso dos modelos Phi deve seguir os princípios de IA responsável da Microsoft:
- Equidade, confiabilidade e segurança
- Privacidade e segurança  
- Inclusão, transparência e responsabilização
- Use o Azure AI Content Safety para aplicações de produção
- Consulte `/md/01.Introduction/01/01.AISafety.md`

### Traduções

- Mais de 50 idiomas são aceitos por meio de uma GitHub Action automatizada
- Traduções no diretório `/translations/`
- Mantidas pelo fluxo de trabalho co-op-translator
- Não edite manualmente os arquivos traduzidos (gerados automaticamente)

### Contribuição

- Siga as diretrizes em `CONTRIBUTING.md`
- Aceite o Contrato de Licença do Colaborador (CLA)
- Cumpra o Código de Conduta de Código Aberto da Microsoft
- Não inclua credenciais nem informações de segurança em commits

### Suporte a várias linguagens

Este é um repositório poliglota com exemplos em:
- **Python** - Fluxos de trabalho de ML/IA, notebooks Jupyter, ajuste fino
- **C#/.NET** - Aplicações empresariais, integração com ONNX Runtime
- **JavaScript** - IA baseada na Web, inferência no navegador com WebGPU

Escolha a linguagem que melhor se adapta ao seu caso de uso e ao destino da implantação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->