# AGENTS.md

## Project Overview

PhiCookBook na one big cookbook repository wey get hands-on examples, tutorials, and documentation for how to work with Microsoft's Phi family of Small Language Models (SLMs). Di repository dey show different use cases like inference, fine-tuning, quantization, RAG implementations, and multimodal applications for different platforms and frameworks.

**Key Technologies:**
- **Languages:** Python, C#/.NET, JavaScript/Node.js
- **Frameworks:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platforms:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Model Types:** Phi-3, Phi-3.5, Phi-4 (text, vision, multimodal, reasoning variations)

**Repository Structure:**
- `/code/` - Working code examples and sample implementations
- `/md/` - Detailed documentation, tutorials, and how-to guides  
- `/translations/` - Multi-language translations (50+ languages via automated workflow)
- `/.devcontainer/` - Dev container configuration (Python 3.12 with Ollama)

## Development Environment Setup

### Using GitHub Codespaces or Dev Containers (Recommended)

1. Open in GitHub Codespaces (fastest):
   - Click the "Open in GitHub Codespaces" badge for README
   - Container go auto-configure with Python 3.12 and Ollama with Phi-3

2. Open for VS Code Dev Containers:
   - Use the "Open in Dev Containers" badge from README
   - Container need 16GB host memory minimum

### Local Setup

**Prerequisites:**
- Python 3.12 or later
- .NET 8.0 SDK (for C# examples)
- Node.js 18+ and npm (for JavaScript examples)
- 16GB RAM minimum wey dem recommend

**Installation:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**For Python Examples:**
Go enter the specific example directories and install dependencies:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**For .NET Examples:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**For JavaScript/Web Examples:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Repository Organization

### Code Examples (`/code/`)

- **01.Introduce/** - Basic introductions and getting started samples
- **03.Finetuning/** and **04.Finetuning/** - Fine-tuning examples with different methods
- **03.Inference/** - Inference examples on different hardware (AIPC, MLX)
- **06.E2E/** - End-to-end application samples
- **07.Lab/** - Laboratory/experimental implementations
- **08.RAG/** - Retrieval-Augmented Generation samples
- **09.UpdateSamples/** - Latest updated samples

### Documentation (`/md/`)

- **01.Introduction/** - Intro guides, environment setup, platform guides
- **02.Application/** - Application samples wey dem organize by type (Text, Code, Vision, Audio, etc.)
- **02.QuickStart/** - Quick start guides for Microsoft Foundry and the OpenAI SDK (`GitHubModel_QuickStart.md` dem migrate am after GitHub Models dem retire am)
- **03.FineTuning/** - Fine-tuning documentation and tutorials
- **04.HOL/** - Hands-on labs (get .NET examples inside)

### File Formats

- **Jupyter Notebooks (`.ipynb`)** - Interactive Python tutorials wey get 📓 mark for README
- **Python Scripts (`.py`)** - Standalone Python examples
- **C# Projects (`.csproj`, `.sln`)** - .NET applications and samples
- **JavaScript (`.js`, `package.json`)** - Web-based and Node.js examples
- **Markdown (`.md`)** - Documentation and guides

## Working with Examples

### Running Jupyter Notebooks

Most examples dey provided as Jupyter notebooks:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Running Python Scripts

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Running .NET Examples

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Or build the whole solution:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Running JavaScript/Web Examples

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testing

Dis repository get example code and tutorials no be like traditional software project wey get unit tests. Validation dey usually done by:

1. **Running the examples** - Every example suppose run without errors
2. **Verifying outputs** - Check say model responses dey correct
3. **Following tutorials** - Step-by-step guides suppose work as dem talk for inside documentation

**Common validation approach:**
- Test example execution for the target environment
- Verify dependencies install well
- Confirm say model download/load well
- Confirm expected behavior match wetin documentation talk

## Code Style and Conventions

### General Guidelines

- Examples suppose clear, well-commented, and educational
- Follow language-specific conventions (PEP 8 for Python, C# standards for .NET)
- Make examples focus on showing specific Phi model capabilities
- Add comments wey explain key concepts and model-specific parameters

### Documentation Standards

**URL Formatting:**
- Use `[text](../../url)` format without extra spaces
- Relative links: Use `./` for current directory, `../` for parent
- No country-specific locales for URLs (avoid `/en-us/`, `/en/`)

**Images:**
- Store all images for `/imgs/` directory
- Use descriptive names with English characters, numbers, and dashes
- Example: `phi-3-architecture.png`

**Markdown Files:**
- Reference actual working examples inside `/code/` directory
- Keep documentation in sync with code changes
- Use 📓 emoji to mark Jupyter notebook links for README

### File Organization

- Code examples for `/code/` organized by topic/feature
- Documentation for `/md/` dey follow code structure if e dey apply
- Keep related files (notebooks, scripts, configs) together inside subdirectories

## Pull Request Guidelines

### Before You Submit

1. **Fork the repository** go your account
2. **Separate PRs by type:**
   - Bug fixes for one PR
   - Documentation updates for another one
   - New examples for separate PRs
   - Typo fixes fit join together

3. **Handle merge conflicts:**
   - Update your local `main` branch before you start to make changes
   - Keep syncing with upstream often

4. **Translation PRs:**
   - Must get translations for ALL files inside the folder
   - Make sure structure follow the original language exactly

### Required Checks

PRs go dey automatically run GitHub workflows to validate:

1. **Relative path validation** - All internal links must work
   - Test links locally: Ctrl+Click for VS Code
   - Use path suggestions from VS Code (`./` or `../`)

2. **URL locale check** - Web URLs no suppose get country locales
   - Remove `/en-us/`, `/en/`, or other language codes
   - Use general international URLs

3. **Broken URL check** - All URLs suppose return 200 status
   - Verify say links dey accessible before you submit
   - Note: Some failures fit be because of network restrictions

### PR Title Format

```
[component] Brief description
```

Examples:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Common Development Patterns

### Working with Phi Models

**Model Loading:**
- Examples dey use different frameworks: Transformers, ONNX Runtime, MLX, OpenVINO
- Models normally dem dey download from Hugging Face or Azure, or run am locally with Foundry Local
- Check say model fit your hardware (CPU, GPU, NPU)

**Inference Patterns:**
- Text generation: Most examples dey use chat/instruct variants
- Vision: Phi-3-vision and Phi-4-multimodal for image understanding
- Audio: Phi-4-multimodal support audio inputs
- Reasoning: Phi-4-reasoning variants for advanced reasoning work

### Platform-Specific Notes

**Microsoft Foundry:**
- Dem need Azure subscription and API keys
- See `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (retired):**
- GitHub Models dem retire on July 30, 2026, and the `azure-ai-inference` beta SDK for August 26, 2026; no add new samples wey dey use dem
- Use the `openai` SDK with Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) or Foundry Local endpoint instead
- See `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Local Inference:**
- ONNX Runtime: Cross-platform, optimized inference
- Ollama: Easy local model management (pre-configured inside dev container)
- Apple MLX: Optimized for Apple Silicon

## Troubleshooting

### Common Issues

**Memory Issues:**
- Phi models need plenty RAM (especially vision/multimodal variations)
- Use quantized models for resource-constrained environments
- See `/md/01.Introduction/04/QuantifyingPhi.md`

**Dependency Conflicts:**
- Python examples fit get specific version requirements
- Use virtual environments for every example
- Check individual `requirements.txt` files

**Model Download Failures:**
- Big models fit timeout for slow connections
- Think about to use cloud environments (Codespaces, Azure)
- Check Hugging Face cache: `~/.cache/huggingface/`

**.NET Project Issues:**
- Make sure say .NET 8.0 SDK dey installed
- Use `dotnet restore` before you start build
- Some projects get CUDA-specific settings (Debug_Cuda)

**JavaScript/Web Examples:**
- Use Node.js 18+ for compatibility
- Clear `node_modules` and install again if problem still dey
- Check browser console for WebGPU compatibility wahala

### Getting Help

- **Discord:** Join Microsoft Foundry Community Discord
- **GitHub Issues:** Report bugs and problems for the repository
- **GitHub Discussions:** Ask questions and share knowledge

## Additional Context

### Responsible AI

All Phi model use suppose follow Microsoft Responsible AI principles:
- Fairness, reliability, safety
- Privacy and security  
- Inclusiveness, transparency, accountability
- Use Azure AI Content Safety for production apps
- See `/md/01.Introduction/01/01.AISafety.md`

### Translations

- 50+ languages dem support with automated GitHub Action
- Translations dey for `/translations/` directory
- Maintained by co-op-translator workflow
- No manually edit translated files (auto-generated)

### Contributing

- Follow guidelines for `CONTRIBUTING.md`
- Agree to Contributor License Agreement (CLA)
- Follow Microsoft Open Source Code of Conduct
- Keep security and credentials comot for commits

### Multi-Language Support

Dis na polyglot repository wey get examples in:
- **Python** - ML/AI workflows, Jupyter notebooks, fine-tuning
- **C#/.NET** - Enterprise applications, ONNX Runtime integration
- **JavaScript** - Web-based AI, browser inference with WebGPU

Choose the language wey fit your use case and deployment target well.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->