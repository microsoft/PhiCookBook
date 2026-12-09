# Phi kuharica: praktični primjeri s Microsoftovim modelima Phi

[![Otvorite i upotrijebite uzorke u GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/microsoft/phicookbook)
[![Otvori u Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/microsoft/phicookbook)

[![GitHubovi suradnici](https://img.shields.io/github/contributors/microsoft/phicookbook.svg)](https://GitHub.com/microsoft/phicookbook/graphs/contributors/?WT.mc_id=aiml-137032-kinfeylo)
[![GitHubovi problemi](https://img.shields.io/github/issues/microsoft/phicookbook.svg)](https://GitHub.com/microsoft/phicookbook/issues/?WT.mc_id=aiml-137032-kinfeylo)
[![GitHubovi zahtjevi za povlačenje](https://img.shields.io/github/issues-pr/microsoft/phicookbook.svg)](https://GitHub.com/microsoft/phicookbook/pulls/?WT.mc_id=aiml-137032-kinfeylo)
[![Dobrodošli su zahtjevi za povlačenje](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com?WT.mc_id=aiml-137032-kinfeylo)

[![GitHubovi promatrači](https://img.shields.io/github/watchers/microsoft/phicookbook.svg?style=social&label=Watch)](https://GitHub.com/microsoft/phicookbook/watchers/?WT.mc_id=aiml-137032-kinfeylo)
[![GitHubova grananja](https://img.shields.io/github/forks/microsoft/phicookbook.svg?style=social&label=Fork)](https://GitHub.com/microsoft/phicookbook/network/?WT.mc_id=aiml-137032-kinfeylo)
[![GitHubove zvjezdice](https://img.shields.io/github/stars/microsoft/phicookbook?style=social&label=Star)](https://GitHub.com/microsoft/phicookbook/stargazers/?WT.mc_id=aiml-137032-kinfeylo)

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://discord.com/invite/ByRwuEEgH4)

Phi je serija AI modela otvorenog koda koju je razvio Microsoft. 

Phi je trenutačno najsnažniji i najisplativiji mali jezični model (SLM), s vrlo dobrim rezultatima u višejezičnim zadacima, zaključivanju, generiranju teksta/chata, kodiranju, slikama, zvuku i drugim scenarijima. 

Phi možete implementirati u oblaku ili na rubnim uređajima te jednostavno stvarati generativne AI aplikacije uz ograničenu računalnu snagu.

Za početak rada s ovim resursom slijedite ove korake :
1. **Razgranajte repozitorij**: kliknite [![GitHubova grananja](https://img.shields.io/github/forks/microsoft/phicookbook.svg?style=social&label=Fork)](https://GitHub.com/microsoft/phicookbook/network/?WT.mc_id=aiml-137032-kinfeylo)
2. **Klonirajte repozitorij**: `git clone https://github.com/microsoft/PhiCookBook.git`
3. [**Pridružite se Microsoft AI Discord zajednici i upoznajte stručnjake i druge programere**](https://discord.com/invite/ByRwuEEgH4?WT.mc_id=aiml-137032-kinfeylo)

![naslovna](../../translated_images/hr/cover.eb18d1b9605d754b.webp)

### 🌐 Podrška za više jezika

#### Prijevodi koje održava [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bugarski](../bg/README.md) | [Burmanski (Mjanmar)](../my/README.md) | [Kineski (pojednostavljeni)](../zh-CN/README.md) | [Kineski (tradicionalni, Hong Kong)](../zh-HK/README.md) | [Kineski (tradicionalni, Makao)](../zh-MO/README.md) | [Kineski (tradicionalni, Tajvan)](../zh-TW/README.md) | [Hrvatski](./README.md) | [Češki](../cs/README.md) | [Danski](../da/README.md) | [Nizozemski](../nl/README.md) | [Estonski](../et/README.md) | [Finski](../fi/README.md) | [Francuski](../fr/README.md) | [Njemački](../de/README.md) | [Grčki](../el/README.md) | [Hebrejski](../he/README.md) | [Hindski](../hi/README.md) | [Mađarski](../hu/README.md) | [Indonezijski](../id/README.md) | [Talijanski](../it/README.md) | [Japanski](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerski](../km/README.md) | [Korejski](../ko/README.md) | [Litavski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalamski](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigerijski pidžin](../pcm/README.md) | [Norveški](../no/README.md) | [Perzijski (farsi)](../fa/README.md) | [Poljski](../pl/README.md) | [Portugalski (Brazil)](../pt-BR/README.md) | [Portugalski (Portugal)](../pt-PT/README.md) | [Pandžapski (Gurmukhi)](../pa/README.md) | [Rumunjski](../ro/README.md) | [Ruski](../ru/README.md) | [Srpski (ćirilica)](../sr/README.md) | [Slovački](../sk/README.md) | [Slovenski](../sl/README.md) | [Španjolski](../es/README.md) | [Svahili](../sw/README.md) | [Švedski](../sv/README.md) | [Tagalog (filipinski)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajlandski](../th/README.md) | [Turski](../tr/README.md) | [Ukrajinski](../uk/README.md) | [Urdu](../ur/README.md) | [Vijetnamski](../vi/README.md)

> **Radije klonirate lokalno?**
>
> Ovaj repozitorij sadrži prijevode na više od 50 jezika, što znatno povećava veličinu preuzimanja. Za kloniranje bez prijevoda upotrijebite djelomičnu prijavu:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/PhiCookBook.git
> cd PhiCookBook
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/PhiCookBook.git
> cd PhiCookBook
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Tako ćete dobiti sve što vam je potrebno za dovršetak tečaja uz znatno brže preuzimanje.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## Sadržaj

- Uvod
  - [Dobro došli u obitelj Phi](./md/01.Introduction/01/01.PhiFamily.md)
  - [Postavljanje okruženja](./md/01.Introduction/01/01.EnvironmentSetup.md)
  - [Razumijevanje ključnih tehnologija](./md/01.Introduction/01/01.Understandingtech.md)
  - [Sigurnost AI-ja za modele Phi](./md/01.Introduction/01/01.AISafety.md)
  - [Podrška za hardver Phi](./md/01.Introduction/01/01.Hardwaresupport.md)
  - [Modeli Phi i dostupnost na različitim platformama](./md/01.Introduction/01/01.Edgeandcloud.md)
  - [Upotreba Guidance-ai-ja i modela Phi](./md/01.Introduction/01/01.Guidance.md)
  - [Katalog modela Azure AI](https://ai.azure.com)

- Izvođenje zaključivanja pomoću modela Phi u različitim okruženjima
    -  [Hugging Face](./md/01.Introduction/02/01.HF.md)
    -  [Phi uz OpenAI SDK i Microsoft Foundry](./md/01.Introduction/02/02.GitHubModel.md)
    -  [Katalog modela Microsoft Foundry](./md/01.Introduction/02/03.AzureAIFoundry.md)
    -  [Ollama](./md/01.Introduction/02/04.Ollama.md)
    -  [AI Toolkit za VSCode (AITK)](./md/01.Introduction/02/05.AITK.md)
    -  [NVIDIA NIM](./md/01.Introduction/02/06.NVIDIA.md)
    -  [Foundry Local](./md/01.Introduction/02/07.FoundryLocal.md)

- Izvođenje zaključivanja pomoću obitelji Phi
    - [Izvođenje zaključivanja pomoću modela Phi u sustavu iOS](./md/01.Introduction/03/iOS_Inference.md)
    - [Izvođenje zaključivanja pomoću modela Phi u sustavu Android](./md/01.Introduction/03/Android_Inference.md)
    - [Izvođenje zaključivanja pomoću modela Phi na uređaju Jetson](./md/01.Introduction/03/Jetson_Inference.md)
    - [Izvođenje zaključivanja pomoću modela Phi na AI PC-ju](./md/01.Introduction/03/AIPC_Inference.md)
    - [Izvođenje zaključivanja pomoću modela Phi uz Appleov MLX Framework](./md/01.Introduction/03/MLX_Inference.md)
    - [Izvođenje zaključivanja pomoću modela Phi na lokalnom poslužitelju](./md/01.Introduction/03/Local_Server_Inference.md)
    - [Izvođenje zaključivanja pomoću modela Phi na udaljenom poslužitelju uz AI Toolkit](./md/01.Introduction/03/Remote_Interence.md)
    - [Izvođenje zaključivanja pomoću modela Phi uz Rust](./md/01.Introduction/03/Rust_Inference.md)
    - [Izvođenje zaključivanja pomoću modela Phi--Vision lokalno](./md/01.Introduction/03/Vision_Inference.md)
    - [Izvođenje zaključivanja pomoću modela Phi uz Kaito AKS, Azure Containers (službena podrška)](./md/01.Introduction/03/Kaito_Inference.md)
-  [Kvantizacija obitelji Phi](./md/01.Introduction/04/QuantifyingPhi.md)
    - [Kvantizacija modela Phi-3.5 / 4 pomoću llama.cpp](./md/01.Introduction/04/UsingLlamacppQuantifyingPhi.md)
    - [Kvantizacija modela Phi-3.5 / 4 pomoću proširenja Generative AI za onnxruntime](./md/01.Introduction/04/UsingORTGenAIQuantifyingPhi.md)
    - [Kvantizacija modela Phi-3.5 / 4 pomoću Intel OpenVINO](./md/01.Introduction/04/UsingIntelOpenVINOQuantifyingPhi.md)
    - [Kvantizacija modela Phi-3.5 / 4 pomoću Appleova MLX Frameworka](./md/01.Introduction/04/UsingAppleMLXQuantifyingPhi.md)

-  Vrednovanje modela Phi
    - [Response AI](./md/01.Introduction/05/ResponsibleAI.md)
    - [Microsoft Foundry za vrednovanje](./md/01.Introduction/05/AIFoundry.md)
    - [Upotreba Promptflowa za vrednovanje](./md/01.Introduction/05/Promptflow.md)
 
- RAG uz Azure AI Search
    - [Kako upotrijebiti Phi-4-mini i Phi-4-multimodal (RAG) uz Azure AI Search](https://github.com/microsoft/PhiCookBook/blob/main/code/06.E2E/E2E_Phi-4-RAG-Azure-AI-Search.ipynb)
    - [Lokalni hibridni RAG bez oblaka uz SQLite FTS5 i phi-4-mini](https://github.com/microsoft/PhiCookBook/blob/main/code/06.E2E/E2E_Phi-4-mini_Local_Hybrid_RAG_SQLite_FTS5.ipynb)

- Primjeri razvoja aplikacija Phi
  - Tekstualne i chat aplikacije
    - Primjeri za Phi-4 
      - [📓] [Razgovarajte s modelom Phi-4-mini ONNX](./md/02.Application/01.TextAndChat/Phi4/ChatWithPhi4ONNX/README.md)
      - [Razgovarajte s lokalnim modelom Phi-4 ONNX za .NET](../../md/04.HOL/dotnet/src/LabsPhi4-Chat-01OnnxRuntime)
      - [Konzolna aplikacija za chat .NET s modelom Phi-4 ONNX uz Sementic Kernel](../../md/04.HOL/dotnet/src/LabsPhi4-Chat-02SK)
    - Primjeri za Phi-3 / 3.5
      - [Lokalni chatbot u pregledniku uz Phi3, ONNX Runtime Web i WebGPU](https://github.com/microsoft/onnxruntime-inference-examples/tree/main/js/chat)
      - [OpenVino Chat](./md/02.Application/01.TextAndChat/Phi3/E2E_OpenVino_Chat.md)
      - [Više modela – interaktivni Phi-3-mini i OpenAI Whisper](./md/02.Application/01.TextAndChat/Phi3/E2E_Phi-3-mini_with_whisper.md)
      - [MLFlow – izrada omotača i upotreba modela Phi-3 s MLFlowom](./md//02.Application/01.TextAndChat/Phi3/E2E_Phi-3-MLflow.md)
      - [Optimizacija modela – optimizacija modela Phi-3-min za ONNX Runtime Web uz Olive](https://github.com/microsoft/Olive/tree/main/examples/phi3)
      - [Aplikacija WinUI3 s modelom Phi-3 mini-4k-instruct-onnx](https://github.com/microsoft/Phi3-Chat-WinUI3-Sample/)
      -[Primjer aplikacije za bilješke s umjetnom inteligencijom WinUI3 Multi Model](https://github.com/microsoft/ai-powered-notes-winui3-sample)
      - [Dodatno treniranje i integracija prilagođenih modela Phi-3 uz Prompt flow](./md/02.Application/01.TextAndChat/Phi3/E2E_Phi-3-FineTuning_PromptFlow_Integration.md)
      - [Dodatno treniranje i integracija prilagođenih modela Phi-3 uz Prompt flow u Microsoft Foundry](./md/02.Application/01.TextAndChat/Phi3/E2E_Phi-3-FineTuning_PromptFlow_Integration_AIFoundry.md)
      - [Vrednovanje dodatno treniranih modela Phi-3 / Phi-3.5 u Microsoft Foundryju s naglaskom na Microsoftova načela odgovornog AI-ja](./md/02.Application/01.TextAndChat/Phi3/E2E_Phi-3-Evaluation_AIFoundry.md)
      - [📓] [Primjer predviđanja jezika Phi-3.5-mini-instruct (kineski/engleski)](./md/02.Application/01.TextAndChat/Phi3/phi3-instruct-demo.ipynb)
      - [Chatbot RAG s modelom Phi-3.5-Instruct i WebGPU-om](./md/02.Application/01.TextAndChat/Phi3/WebGPUWithPhi35Readme.md)
      - [Upotreba GPU-a sustava Windows za izradu rješenja Prompt flow s modelom Phi-3.5-Instruct ONNX](./md/02.Application/01.TextAndChat/Phi3/UsingPromptFlowWithONNX.md)
      - [Izrada aplikacije za Android uz Microsoft Phi-3.5 tflite](./md/02.Application/01.TextAndChat/Phi3/UsingPhi35TFLiteCreateAndroidApp.md)
      - [Primjer pitanja i odgovora za .NET uz lokalni model ONNX Phi-3 i Microsoft.ML.OnnxRuntime](../../md/04.HOL/dotnet/src/LabsPhi301)
      - [Konzolna aplikacija za chat .NET uz Semantic Kernel i Phi-3](../../md/04.HOL/dotnet/src/LabsPhi302)

  - Primjeri temeljeni na kodu 
    - Primjeri za Phi-4 
      - [📓] [Generirajte projektni kod pomoću modela Phi-4-multimodal](./md/02.Application/02.Code/Phi4/GenProjectCode/README.md)
    - Primjeri za Phi-3 / 3.5
      - [Izradite vlastiti GitHub Copilot Chat za Visual Studio Code uz obitelj Microsoft Phi-3](./md/02.Application/02.Code/Phi3/VSCodeExt/README.md)
      - [Izradite agenta za Visual Studio Code Copilot Chat uz Phi i Microsoft Foundry](/md/02.Application/02.Code/Phi3/CreateVSCodeChatAgentWithGitHubModels.md)

  - Primjeri naprednog zaključivanja
    - Primjeri za Phi-4 
      - [📓] [Primjeri za Phi-4-mini-reasoning ili Phi-4-reasoning](./md/02.Application/03.AdvancedReasoning/Phi4/AdvancedResoningPhi4mini/README.md)
      - [📓] [Dodatno prilagođavanje modela Phi-4-mini-reasoning pomoću Microsoft Olivea](./md/02.Application/03.AdvancedReasoning/Phi4/AdvancedResoningPhi4mini/olive_ft_phi_4_reasoning_with_medicaldata.ipynb)
      - [📓] [Dodatno prilagođavanje modela Phi-4-mini-reasoning pomoću Apple MLX-a](./md/02.Application/03.AdvancedReasoning/Phi4/AdvancedResoningPhi4mini/mlx_ft_phi_4_reasoning_with_medicaldata.ipynb)
      - [📓] [Phi-4-mini-reasoning uz OpenAI SDK i Microsoft Foundry](./md/02.Application/02.Code/Phi4r/github_models_inference.ipynb)
      - [📓] [Phi-4-mini-reasoning uz Microsoft Foundry Models](./md/02.Application/02.Code/Phi4r/azure_models_inference.ipynb)
      - [📓] [Evaluacija deduktivnog i abduktivnog zaključivanja pomoću modela Phi-4-mini-reasoning](./md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/README.md)
  - Demonstracije
      - [Demonstracije modela Phi-4-mini na platformi Hugging Face Spaces](https://huggingface.co/spaces/microsoft/phi-4-mini?WT.mc_id=aiml-137032-kinfeylo)
      - [Demonstracije modela Phi-4-multimodal na platformi Hugginge Face Spaces](https://huggingface.co/spaces/microsoft/phi-4-multimodal?WT.mc_id=aiml-137032-kinfeylo)
  - Primjeri za obradu slike
    - Primjeri za Phi-4 
      - [📓] [Upotreba modela Phi-4-multimodal za čitanje slika i generiranje koda](./md/02.Application/04.Vision/Phi4/CreateFrontend/README.md) 
    - Primjeri za Phi-3 / 3.5
      -  [📓][Phi-3-vision - pretvaranje teksta na slici u tekst](./md/02.Application/04.Vision/Phi3/E2E_Phi-3-vision-image-text-to-text-online-endpoint.ipynb)
      - [Phi-3-vision-ONNX](https://onnxruntime.ai/docs/genai/tutorials/phi3-v.html)
      - [📓][CLIP ugrađivanje za Phi-3-vision](./md/02.Application/04.Vision/Phi3/E2E_Phi-3-vision-image-text-to-text-online-endpoint.ipynb)
      - [DEMO: Recikliranje pomoću modela Phi-3](https://github.com/jennifermarsman/PhiRecycling/)
      - [Phi-3-vision - vizualni jezični asistent - uz Phi3-Vision i OpenVINO](https://docs.openvino.ai/nightly/notebooks/phi-3-vision-with-output.html)
      - [Phi-3 Vision Nvidia NIM](./md/02.Application/04.Vision/Phi3/E2E_Nvidia_NIM_Vision.md)
      - [Phi-3 Vision OpenVino](./md/02.Application/04.Vision/Phi3/E2E_OpenVino_Phi3Vision.md)
      - [📓][Primjer za Phi-3.5 Vision s više kadrova ili slika](./md/02.Application/04.Vision/Phi3/phi3-vision-demo.ipynb)
      - [Lokalni ONNX model Phi-3 Vision koji koristi Microsoft.ML.OnnxRuntime .NET](../../md/04.HOL/dotnet/src/LabsPhi303)
      - [Lokalni ONNX model Phi-3 Vision s izbornikom koji koristi Microsoft.ML.OnnxRuntime .NET](../../md/04.HOL/dotnet/src/LabsPhi304)

  - Primjeri zaključivanja i obrade slike
    - Phi-4-Reasoning-Vision-15B 
      - [📓] [Upotreba modela Phi-4-Reasoning-Vision-15B za otkrivanje nepropisnog prelaska ceste](./md/02.Application/10.ReasoningVision/Phi_4_reasoning_vision_15b_Jaywalking.ipynb)
      - [📓] [Upotreba modela Phi-4-Reasoning-Vision-15B za matematiku](./md/02.Application/10.ReasoningVision/Phi_4_reasoning_vision_15b_Math.ipynb)
      - [📓] [Upotreba modela Phi-4-Reasoning-Vision-15B za otkrivanje korisničkog sučelja](./md/02.Application/10.ReasoningVision/Phi_4_reasoning_vision_15b_ui.ipynb)

  - Matematički primjeri
    -  Primjeri za Phi-4-Mini-Flash-Reasoning-Instruct  [Matematička demonstracija s modelom Phi-4-Mini-Flash-Reasoning-Instruct](./md/02.Application/09.Math/MathDemo.ipynb)

  - Primjeri za obradu zvuka
    - Primjeri za Phi-4 
      - [📓] [Izdvajanje transkripata zvučnih zapisa pomoću modela Phi-4-multimodal](./md/02.Application/05.Audio/Phi4/Transciption/README.md)
      - [📓] [Primjer obrade zvuka pomoću modela Phi-4-multimodal](./md/02.Application/05.Audio/Phi4/Siri/demo.ipynb)
      - [📓] [Primjer prevođenja govora pomoću modela Phi-4-multimodal](./md/02.Application/05.Audio/Phi4/Translate/demo.ipynb)
      - [.NET konzolna aplikacija koja koristi Phi-4-multimodal Audio za analizu zvučne datoteke i generiranje transkripta](../../md/04.HOL/dotnet/src/LabsPhi4-MultiModal-02Audio)

  - Primjeri za MOE
    - Primjeri za Phi-3 / 3.5
      - [📓] [Primjer primjene modela Phi-3.5 s mješavinom stručnjaka (MoE) na društvenim mrežama](./md/02.Application/06.MoE/Phi3/phi3_moe_demo.ipynb)
      - [📓] [Izgradnja tijeka generiranja potpomognutog dohvatom (RAG) uz NVIDIA NIM Phi-3 MOE, Azure AI Search i LlamaIndex](./md/02.Application/06.MoE/Phi3/azure-ai-search-nvidia-rag.ipynb)
      - 
  - Primjeri pozivanja funkcija
    - Primjeri za Phi-4 🆕
      -  [📓] [Upotreba pozivanja funkcija s modelom Phi-4-mini](./md/02.Application/07.FunctionCalling/Phi4/FunctionCallingBasic/README.md)
      -  [📓] [Upotreba pozivanja funkcija za stvaranje sustava s više agenata pomoću modela Phi-4-mini](./md/02.Application/07.FunctionCalling/Phi4/Multiagents/Phi_4_mini_multiagent.ipynb)
      -  [📓] [Upotreba pozivanja funkcija s Ollamom](./md/02.Application/07.FunctionCalling/Phi4/Ollama/ollama_functioncalling.ipynb)
      -  [📓] [Upotreba pozivanja funkcija s ONNX-om](./md/02.Application/07.FunctionCalling/Phi4/ONNX/onnx_parallel_functioncalling.ipynb)
  - Primjeri kombiniranja modaliteta
    - Primjeri za Phi-4 🆕
      -  [📓] [Upotreba modela Phi-4-multimodal kao tehnološkog novinara](./md/02.Application/08.Multimodel/Phi4/TechJournalist/phi_4_mm_audio_text_publish_news.ipynb)
      - [.NET konzolna aplikacija koja koristi Phi-4-multimodal za analizu slika](../../md/04.HOL/dotnet/src/LabsPhi4-MultiModal-01Images)

- Primjeri dodatnog prilagođavanja modela Phi
  - [Scenariji dodatnog prilagođavanja](./md/03.FineTuning/FineTuning_Scenarios.md)
  - [Dodatno prilagođavanje u odnosu na RAG](./md/03.FineTuning/FineTuning_vs_RAG.md)
  - [Dodatno prilagođavanje: neka Phi-3 postane stručnjak za određenu industriju](./md/03.FineTuning/LetPhi3gotoIndustriy.md)
  - [Dodatno prilagođavanje modela Phi-3 pomoću AI Toolkita za VS Code](./md/03.FineTuning/Finetuning_VSCodeaitoolkit.md)
  - [Dodatno prilagođavanje modela Phi-3 pomoću usluge Azure Machine Learning Service](./md/03.FineTuning/Introduce_AzureML.md)
  - [Dodatno prilagođavanje modela Phi-3 pomoću Lore](./md/03.FineTuning/FineTuning_Lora.md)
  - [Dodatno prilagođavanje modela Phi-3 pomoću QLore](./md/03.FineTuning/FineTuning_Qlora.md)
  - [Dodatno prilagođavanje modela Phi-3 pomoću platforme Microsoft Foundry](./md/03.FineTuning/FineTuning_AIFoundry.md)
  - [Dodatno prilagođavanje modela Phi-3 pomoću Azure ML CLI/SDK-a](./md/03.FineTuning/FineTuning_MLSDK.md)
  - [Dodatno prilagođavanje pomoću Microsoft Olivea](./md/03.FineTuning/FineTuning_MicrosoftOlive.md)
  - [Praktična vježba dodatnog prilagođavanja pomoću Microsoft Olivea](./md/03.FineTuning/olive-lab/readme.md)
  - [Dodatno prilagođavanje modela Phi-3-vision pomoću Weights and Bias](./md/03.FineTuning/FineTuning_Phi-3-visionWandB.md)
  - [Dodatno prilagođavanje modela Phi-3 pomoću okvira Apple MLX](./md/03.FineTuning/FineTuning_MLX.md)
  - [Dodatno prilagođavanje modela Phi-3-vision (službena podrška)](./md/03.FineTuning/FineTuning_Vision.md)
  - [Dodatno prilagođavanje modela Phi-3 pomoću Kaito AKS-a , Azure Containersa(službena podrška)](./md/03.FineTuning/FineTuning_Kaito.md)
  - [Dodatno prilagođavanje modela Phi-3 i 3.5 Vision](https://github.com/2U1/Phi3-Vision-Finetune)

- Praktične vježbe
  - [Istraživanje najsuvremenijih modela: LLM-ovi, SLM-ovi, lokalni razvoj i još mnogo toga](https://github.com/microsoft/aitour-exploring-cutting-edge-models)
  - [Otkrivanje potencijala obrade prirodnog jezika: dodatno prilagođavanje pomoću Microsoft Olivea](https://github.com/azure/Ignite_FineTuning_workshop)

- Znanstveni radovi i publikacije
  - [Udžbenici su sve što vam treba II: tehničko izvješće za phi-1.5](https://arxiv.org/abs/2309.05463)
  - [Tehničko izvješće za Phi-3: vrlo sposoban jezični model lokalno na vašem telefonu](https://arxiv.org/abs/2404.14219)
  - [Tehničko izvješće za Phi-4](https://arxiv.org/abs/2412.08905)
  - [Tehničko izvješće za Phi-4-Mini: kompaktni, ali snažni multimodalni jezični modeli pomoću mješavine LoRA](https://arxiv.org/abs/2503.01743)
  - [Optimizacija malih jezičnih modela za pozivanje funkcija u vozilu](https://arxiv.org/abs/2501.02342)
  - [(WhyPHI) Dodatno prilagođavanje modela PHI-3 za odgovaranje na pitanja s višestrukim izborom: metodologija, rezultati i izazovi](https://arxiv.org/abs/2501.01588)
  - [Tehničko izvješće za Phi-4-reasoning](https://www.microsoft.com/en-us/research/wp-content/uploads/2025/04/phi_4_reasoning.pdf)
  - [Tehničko izvješće za Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

## Upotreba modela Phi

### Phi na platformi Microsoft Foundry

Možete naučiti kako upotrebljavati Microsoft Phi i kako izgraditi cjelovita rješenja na različitim hardverskim uređajima. Kako biste sami isprobali Phi, počnite eksperimentirati s modelima i prilagođavati Phi svojim scenarijima pomoću [kataloga modela Microsoft Foundry Azure AI](https://aka.ms/phi3-azure-ai), a više možete saznati u uvodu u [Microsoft Foundry](/md/02.QuickStart/AzureAIFoundry_QuickStart.md)

**Okruženje za isprobavanje**
Svaki model ima namjensko okruženje za testiranje modela [Azure AI Playground](https://aka.ms/try-phi3).

### Phi uz OpenAI SDK

Ovi su primjeri prethodno koristili GitHub Models, koji je ukinut u srpnju 2026. Upotrijebite [vodič za brzi početak rada s OpenAI SDK-om](/md/02.QuickStart/GitHubModel_QuickStart.md) uz [Microsoft Foundry](#phi-on-microsoft-foundry) ili [Foundry Local](./md/01.Introduction/02/07.FoundryLocal.md). [Zajedničke upute za postavljanje](./code/README-foundry.md) obuhvaćaju autentifikaciju putem Entra ID-a i lokalnu konfiguraciju.

### Phi na platformi Hugging Face

Model možete pronaći i na platformi [Hugging Face](https://huggingface.co/microsoft)

**Okruženje za isprobavanje**
 [Okruženje za isprobavanje Hugging Chat](https://huggingface.co/chat/models/microsoft/Phi-3-mini-4k-instruct)

 ## 🎒 Ostali tečajevi

Naš tim izrađuje i druge tečajeve! Pogledajte:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j za početnike](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js za početnike](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain za početnike](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD za početnike](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Rubna umjetna inteligencija za početnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za početnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti umjetne inteligencije za početnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativnoj umjetnoj inteligenciji
[![Generativna umjetna inteligencija za početnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Osnove učenja
[![Strojno učenje za početnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Podatkovna znanost za početnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Umjetna inteligencija za početnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetička sigurnost za početnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Razvoj weba za početnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT za početnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj XR-a za početnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o Copilotu
[![Copilot za programiranje u paru s umjetnom inteligencijom](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot avantura](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Odgovorna umjetna inteligencija 

Microsoft je predan pomaganju korisnicima da odgovorno upotrebljavaju naše proizvode s umjetnom inteligencijom, dijeljenju stečenih znanja i izgradnji partnerstava temeljenih na povjerenju pomoću alata kao što su napomene o transparentnosti i procjene učinka. Mnogi od tih resursa mogu se pronaći na [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoftov pristup odgovornoj umjetnoj inteligenciji temelji se na našim načelima pravednosti, pouzdanosti i sigurnosti, privatnosti i zaštite, uključivosti, transparentnosti i odgovornosti.

Veliki modeli za obradu prirodnog jezika, slike i govora - poput onih koji se upotrebljavaju u ovom primjeru - mogu se ponašati na nepravedne, nepouzdane ili uvredljive načine i time uzrokovati štetu. Pročitajte [napomenu o transparentnosti usluge Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) kako biste se informirali o rizicima i ograničenjima.

Preporučeni pristup ublažavanju tih rizika jest uključiti sigurnosni sustav u svoju arhitekturu koji može otkriti i spriječiti štetno ponašanje. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) pruža neovisan sloj zaštite koji može otkriti štetan sadržaj koji generiraju korisnici i umjetna inteligencija u aplikacijama i uslugama. Azure AI Content Safety uključuje API-je za tekst i slike koji vam omogućuju otkrivanje štetnog materijala. U sklopu Microsoft Foundryja, usluga Content Safety omogućuje vam pregled, istraživanje i isprobavanje oglednog koda za otkrivanje štetnog sadržaja u različitim modalitetima. Sljedeća [dokumentacija za brzi početak rada](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) vodi vas kroz slanje zahtjeva usluzi.

Još jedan aspekt koji treba uzeti u obzir ukupna je učinkovitost aplikacije. Kod aplikacija s više modaliteta i modela smatramo da učinkovitost znači da sustav radi onako kako vi i vaši korisnici očekujete, uključujući to da ne generira štetne rezultate. Važno je procijeniti učinkovitost svoje aplikacije u cjelini pomoću [procjenitelja učinkovitosti, kvalitete, rizika i sigurnosti](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in). Možete i stvarati vlastite [prilagođene procjenitelje](https://learn.microsoft.com/azure/ai-studio/how-to/develop/evaluate-sdk#custom-evaluators) te ih koristiti za procjenu.

Svoju aplikaciju umjetne inteligencije možete procijeniti u razvojnom okruženju pomoću [Azure AI Evaluation SDK-a](https://microsoft.github.io/promptflow/index.html). Na temelju skupa podataka za testiranje ili cilja, rezultati generiranja vaše generativne AI aplikacije kvantitativno se mjere pomoću ugrađenih procjenitelja ili prilagođenih procjenitelja po vašem izboru. Da biste započeli s procjenom sustava pomoću paketa Azure AI Evaluation SDK, slijedite [vodič za brzi početak rada](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Nakon pokretanja procjene možete [vizualizirati rezultate u Microsoft Foundryju](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results). 

## Žigovi

Ovaj projekt može sadržavati žigove ili logotipe projekata, proizvoda ili usluga. Ovlaštena upotreba Microsoftovih žigova ili logotipa podliježe [Microsoftovim smjernicama za žigove i robnu marku](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general), kojih se morate pridržavati.
Upotreba Microsoftovih žigova ili logotipa u izmijenjenim verzijama ovog projekta ne smije izazivati zabunu ni podrazumijevati da Microsoft sponzorira projekt. Svaka upotreba žigova ili logotipa trećih strana podliježe pravilima tih trećih strana.

## Zatražite pomoć

Ako naiđete na poteškoće ili imate pitanja o izradi aplikacija umjetne inteligencije, pridružite se:

[![Microsoft Foundry Discord](https://img.shields.io/badge/Discord-Microsoft_Foundry_Community_Discord-blue?style=for-the-badge&logo=discord&color=5865f2&logoColor=fff)](https://aka.ms/foundry/discord)

Ako imate povratne informacije o proizvodu ili naiđete na pogreške tijekom izrade, posjetite:

[![Forum za razvojne inženjere za Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->