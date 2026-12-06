# Kuharska knjiga Phi: praktični primeri z Microsoftovimi modeli Phi

[![Odprite in uporabite vzorce v GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/microsoft/phicookbook)
[![Odprite v Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/microsoft/phicookbook)

[![Sodelavci na GitHubu](https://img.shields.io/github/contributors/microsoft/phicookbook.svg)](https://GitHub.com/microsoft/phicookbook/graphs/contributors/?WT.mc_id=aiml-137032-kinfeylo)
[![Težave na GitHubu](https://img.shields.io/github/issues/microsoft/phicookbook.svg)](https://GitHub.com/microsoft/phicookbook/issues/?WT.mc_id=aiml-137032-kinfeylo)
[![Zahtevki za pridružitev na GitHubu](https://img.shields.io/github/issues-pr/microsoft/phicookbook.svg)](https://GitHub.com/microsoft/phicookbook/pulls/?WT.mc_id=aiml-137032-kinfeylo)
[![Prispevki dobrodošli](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com?WT.mc_id=aiml-137032-kinfeylo)

[![Opazovalci na GitHubu](https://img.shields.io/github/watchers/microsoft/phicookbook.svg?style=social&label=Watch)](https://GitHub.com/microsoft/phicookbook/watchers/?WT.mc_id=aiml-137032-kinfeylo)
[![Razcepi na GitHubu](https://img.shields.io/github/forks/microsoft/phicookbook.svg?style=social&label=Fork)](https://GitHub.com/microsoft/phicookbook/network/?WT.mc_id=aiml-137032-kinfeylo)
[![Zvezdice na GitHubu](https://img.shields.io/github/stars/microsoft/phicookbook?style=social&label=Star)](https://GitHub.com/microsoft/phicookbook/stargazers/?WT.mc_id=aiml-137032-kinfeylo)

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://discord.com/invite/ByRwuEEgH4)

Phi je serija odprtokodnih modelov umetne inteligence, ki jih je razvil Microsoft.

Phi je trenutno najzmogljivejši in stroškovno najučinkovitejši majhen jezikovni model (SLM), z zelo dobrimi rezultati pri večjezičnosti, sklepanju, ustvarjanju besedil/pogovorov, programiranju, slikah, zvoku in drugih scenarijih.

Phi lahko uvedete v oblak ali na robne naprave in z omejeno računsko močjo preprosto ustvarite generativne aplikacije umetne inteligence.

Za začetek uporabe teh virov sledite tem korakom:
1. **Razcepite repozitorij**: kliknite [![Razcepi na GitHubu](https://img.shields.io/github/forks/microsoft/phicookbook.svg?style=social&label=Fork)](https://GitHub.com/microsoft/phicookbook/network/?WT.mc_id=aiml-137032-kinfeylo)
2. **Klonirajte repozitorij**: `git clone https://github.com/microsoft/PhiCookBook.git`
3. [**Pridružite se skupnosti Microsoft AI Discord ter spoznajte strokovnjake in druge razvijalce**](https://discord.com/invite/ByRwuEEgH4?WT.mc_id=aiml-137032-kinfeylo)

![naslovnica](../../translated_images/sl/cover.eb18d1b9605d754b.webp)

### 🌐 Večjezična podpora

#### Prevodi, vzdrževani s [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabščina](../ar/README.md) | [bengalščina](../bn/README.md) | [bolgarščina](../bg/README.md) | [burmanščina (mjanmarščina)](../my/README.md) | [kitajščina (poenostavljena)](../zh-CN/README.md) | [kitajščina (tradicionalna, Hongkong)](../zh-HK/README.md) | [kitajščina (tradicionalna, Macao)](../zh-MO/README.md) | [kitajščina (tradicionalna, Tajvan)](../zh-TW/README.md) | [hrvaščina](../hr/README.md) | [češčina](../cs/README.md) | [danščina](../da/README.md) | [nizozemščina](../nl/README.md) | [estonščina](../et/README.md) | [finščina](../fi/README.md) | [francoščina](../fr/README.md) | [nemščina](../de/README.md) | [grščina](../el/README.md) | [hebrejščina](../he/README.md) | [hindijščina](../hi/README.md) | [madžarščina](../hu/README.md) | [indonezijščina](../id/README.md) | [italijanščina](../it/README.md) | [japonščina](../ja/README.md) | [kanada](../kn/README.md) | [kmerščina](../km/README.md) | [korejščina](../ko/README.md) | [litovščina](../lt/README.md) | [malajščina](../ms/README.md) | [malajalamščina](../ml/README.md) | [maratščina](../mr/README.md) | [nepalščina](../ne/README.md) | [nigerijska pidžinščina](../pcm/README.md) | [norveščina](../no/README.md) | [perzijščina (farsi)](../fa/README.md) | [poljščina](../pl/README.md) | [portugalščina (Brazilija)](../pt-BR/README.md) | [portugalščina (Portugalska)](../pt-PT/README.md) | [pandžabščina (gurmuki)](../pa/README.md) | [romunščina](../ro/README.md) | [ruščina](../ru/README.md) | [srbščina (cirilica)](../sr/README.md) | [slovaščina](../sk/README.md) | [slovenščina](./README.md) | [španščina](../es/README.md) | [svahilščina](../sw/README.md) | [švedščina](../sv/README.md) | [tagaloščina (filipinščina)](../tl/README.md) | [tamilščina](../ta/README.md) | [telugujščina](../te/README.md) | [tajščina](../th/README.md) | [turščina](../tr/README.md) | [ukrajinščina](../uk/README.md) | [urdujščina](../ur/README.md) | [vietnamščina](../vi/README.md)

> **Želite raje klonirati lokalno?**
>
> Ta repozitorij vključuje prevode v več kot 50 jezikov, kar znatno poveča velikost prenosa. Če želite klonirati brez prevodov, uporabite delni prenos:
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
> Tako boste dobili vse, kar potrebujete za dokončanje tečaja, prenos pa bo precej hitrejši.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## Kazalo vsebine

- Uvod
  - [Dobrodošli v družini Phi](./md/01.Introduction/01/01.PhiFamily.md)
  - [Nastavitev okolja](./md/01.Introduction/01/01.EnvironmentSetup.md)
  - [Razumevanje ključnih tehnologij](./md/01.Introduction/01/01.Understandingtech.md)
  - [Varnost umetne inteligence za modele Phi](./md/01.Introduction/01/01.AISafety.md)
  - [Podpora strojne opreme Phi](./md/01.Introduction/01/01.Hardwaresupport.md)
  - [Modeli Phi in njihova razpoložljivost na različnih platformah](./md/01.Introduction/01/01.Edgeandcloud.md)
  - [Uporaba Guidance-ai in Phi](./md/01.Introduction/01/01.Guidance.md)
  - [Katalog modelov Azure AI](https://ai.azure.com)

- Izvajanje sklepanja z Phi v različnih okoljih
    -  [Hugging Face](./md/01.Introduction/02/01.HF.md)
    -  [Phi z OpenAI SDK in Microsoft Foundry](./md/01.Introduction/02/02.GitHubModel.md)
    -  [Katalog modelov Microsoft Foundry](./md/01.Introduction/02/03.AzureAIFoundry.md)
    -  [Ollama](./md/01.Introduction/02/04.Ollama.md)
    -  [AI Toolkit VSCode (AITK)](./md/01.Introduction/02/05.AITK.md)
    -  [NVIDIA NIM](./md/01.Introduction/02/06.NVIDIA.md)
    -  [Foundry Local](./md/01.Introduction/02/07.FoundryLocal.md)

- Izvajanje sklepanja z družino Phi
    - [Izvajanje sklepanja s Phi v iOS](./md/01.Introduction/03/iOS_Inference.md)
    - [Izvajanje sklepanja s Phi v Androidu](./md/01.Introduction/03/Android_Inference.md)
    - [Izvajanje sklepanja s Phi v Jetsonu](./md/01.Introduction/03/Jetson_Inference.md)
    - [Izvajanje sklepanja s Phi v računalniku z umetno inteligenco](./md/01.Introduction/03/AIPC_Inference.md)
    - [Izvajanje sklepanja s Phi z ogrodjem Apple MLX](./md/01.Introduction/03/MLX_Inference.md)
    - [Izvajanje sklepanja s Phi v lokalnem strežniku](./md/01.Introduction/03/Local_Server_Inference.md)
    - [Izvajanje sklepanja s Phi na oddaljenem strežniku z uporabo AI Toolkit](./md/01.Introduction/03/Remote_Interence.md)
    - [Izvajanje sklepanja s Phi z Rustom](./md/01.Introduction/03/Rust_Inference.md)
    - [Izvajanje sklepanja s Phi--Vision lokalno](./md/01.Introduction/03/Vision_Inference.md)
    - [Izvajanje sklepanja s Phi z Kaito AKS, Azure Containers (uradna podpora)](./md/01.Introduction/03/Kaito_Inference.md)
-  [Kvantizacija družine Phi](./md/01.Introduction/04/QuantifyingPhi.md)
    - [Kvantizacija Phi-3.5 / 4 z uporabo llama.cpp](./md/01.Introduction/04/UsingLlamacppQuantifyingPhi.md)
    - [Kvantizacija Phi-3.5 / 4 z uporabo razširitev generativne umetne inteligence za onnxruntime](./md/01.Introduction/04/UsingORTGenAIQuantifyingPhi.md)
    - [Kvantizacija Phi-3.5 / 4 z uporabo Intel OpenVINO](./md/01.Introduction/04/UsingIntelOpenVINOQuantifyingPhi.md)
    - [Kvantizacija Phi-3.5 / 4 z uporabo ogrodja Apple MLX](./md/01.Introduction/04/UsingAppleMLXQuantifyingPhi.md)

-  [Vrednotenje Phi]
    - [Response AI](./md/01.Introduction/05/ResponsibleAI.md)
    - [Microsoft Foundry za vrednotenje](./md/01.Introduction/05/AIFoundry.md)
    - [Uporaba Promptflow za vrednotenje](./md/01.Introduction/05/Promptflow.md)
 
- RAG z Azure AI Search
    - [Kako uporabljati Phi-4-mini in Phi-4-multimodal (RAG) z Azure AI Search](https://github.com/microsoft/PhiCookBook/blob/main/code/06.E2E/E2E_Phi-4-RAG-Azure-AI-Search.ipynb)
    - [Lokalni hibridni RAG brez oblaka s SQLite FTS5 in phi-4-mini](https://github.com/microsoft/PhiCookBook/blob/main/code/06.E2E/E2E_Phi-4-mini_Local_Hybrid_RAG_SQLite_FTS5.ipynb)

- Primeri razvoja aplikacij s Phi
  - Besedilne in pogovorne aplikacije
    - Primeri za Phi-4
      - [📓] [Pogovor s Phi-4-mini ONNX Model](./md/02.Application/01.TextAndChat/Phi4/ChatWithPhi4ONNX/README.md)
      - [Pogovor z lokalnim modelom Phi-4 ONNX .NET](../../md/04.HOL/dotnet/src/LabsPhi4-Chat-01OnnxRuntime)
      - [Konzolna aplikacija .NET za pogovor s Phi-4 ONNX z uporabo Semantic Kernel](../../md/04.HOL/dotnet/src/LabsPhi4-Chat-02SK)
    - Primeri za Phi-3 / 3.5
      - [Lokalni klepetalni robot v brskalniku z uporabo Phi3, ONNX Runtime Web in WebGPU](https://github.com/microsoft/onnxruntime-inference-examples/tree/main/js/chat)
      - [Klepet OpenVino](./md/02.Application/01.TextAndChat/Phi3/E2E_OpenVino_Chat.md)
      - [Več modelov – interaktivna modela Phi-3-mini in OpenAI Whisper](./md/02.Application/01.TextAndChat/Phi3/E2E_Phi-3-mini_with_whisper.md)
      - [MLFlow – izdelava ovojnice in uporaba Phi-3 z MLFlow](./md//02.Application/01.TextAndChat/Phi3/E2E_Phi-3-MLflow.md)
      - [Optimizacija modela – kako optimizirati model Phi-3-min za ONNX Runtime Web z Olive](https://github.com/microsoft/Olive/tree/main/examples/phi3)
      - [Aplikacija WinUI3 s Phi-3 mini-4k-instruct-onnx](https://github.com/microsoft/Phi3-Chat-WinUI3-Sample/)
      -[Primer aplikacije za zapiske z umetno inteligenco WinUI3 Multi Model](https://github.com/microsoft/ai-powered-notes-winui3-sample)
      - [Natančno prilagodite in integrirajte modele Phi-3 po meri s Prompt flow](./md/02.Application/01.TextAndChat/Phi3/E2E_Phi-3-FineTuning_PromptFlow_Integration.md)
      - [Natančno prilagodite in integrirajte modele Phi-3 po meri s Prompt flow v Microsoft Foundry](./md/02.Application/01.TextAndChat/Phi3/E2E_Phi-3-FineTuning_PromptFlow_Integration_AIFoundry.md)
      - [Vrednotenje natančno prilagojenega modela Phi-3 / Phi-3.5 v Microsoft Foundry s poudarkom na Microsoftovih načelih odgovorne umetne inteligence](./md/02.Application/01.TextAndChat/Phi3/E2E_Phi-3-Evaluation_AIFoundry.md)
      - [📓] [Primer napovedovanja jezika Phi-3.5-mini-instruct (kitajščina/angleščina)](./md/02.Application/01.TextAndChat/Phi3/phi3-instruct-demo.ipynb)
      - [Klepetalni robot RAG Phi-3.5-Instruct WebGPU](./md/02.Application/01.TextAndChat/Phi3/WebGPUWithPhi35Readme.md)
      - [Uporaba grafičnega procesorja Windows za ustvarjanje rešitve Prompt flow s Phi-3.5-Instruct ONNX](./md/02.Application/01.TextAndChat/Phi3/UsingPromptFlowWithONNX.md)
      - [Uporaba Microsoft Phi-3.5 tflite za izdelavo aplikacije za Android](./md/02.Application/01.TextAndChat/Phi3/UsingPhi35TFLiteCreateAndroidApp.md)
      - [Primer vprašanj in odgovorov .NET z uporabo lokalnega modela ONNX Phi-3 prek Microsoft.ML.OnnxRuntime](../../md/04.HOL/dotnet/src/LabsPhi301)
      - [Konzolna aplikacija .NET za pogovor s Semantic Kernel in Phi-3](../../md/04.HOL/dotnet/src/LabsPhi302)

  - Primeri, ki temeljijo na kodi
    - Primeri za Phi-4
      - [📓] [Ustvarjanje kode projekta z uporabo Phi-4-multimodal](./md/02.Application/02.Code/Phi4/GenProjectCode/README.md)
    - Primeri za Phi-3 / 3.5
      - [Ustvarite svoj klepet GitHub Copilot za Visual Studio Code z družino Microsoft Phi-3](./md/02.Application/02.Code/Phi3/VSCodeExt/README.md)
      - [Ustvarite agenta Copilot Chat za Visual Studio Code s Phi in Microsoft Foundry](/md/02.Application/02.Code/Phi3/CreateVSCodeChatAgentWithGitHubModels.md)

  - Primeri naprednega sklepanja
    - Primeri za Phi-4
      - [📓] [Primeri za Phi-4-mini-reasoning ali Phi-4-reasoning](./md/02.Application/03.AdvancedReasoning/Phi4/AdvancedResoningPhi4mini/README.md)
      - [📓] [Dodatno učenje modela Phi-4-mini-reasoning z Microsoft Olive](./md/02.Application/03.AdvancedReasoning/Phi4/AdvancedResoningPhi4mini/olive_ft_phi_4_reasoning_with_medicaldata.ipynb)
      - [📓] [Dodatno učenje modela Phi-4-mini-reasoning z Apple MLX](./md/02.Application/03.AdvancedReasoning/Phi4/AdvancedResoningPhi4mini/mlx_ft_phi_4_reasoning_with_medicaldata.ipynb)
      - [📓] [Phi-4-mini-reasoning z OpenAI SDK in Microsoft Foundry](./md/02.Application/02.Code/Phi4r/github_models_inference.ipynb)
      - [📓] [Phi-4-mini-reasoning z Microsoft Foundry Models](./md/02.Application/02.Code/Phi4r/azure_models_inference.ipynb)
      - [📓] [Vrednotenje deduktivnega in abduktivnega sklepanja z modelom Phi-4-mini-reasoning](./md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/README.md)
  - Predstavitve
      - [Predstavitve Phi-4-mini, gostovane na Hugging Face Spaces](https://huggingface.co/spaces/microsoft/phi-4-mini?WT.mc_id=aiml-137032-kinfeylo)
      - [Predstavitve Phi-4-multimodal, gostovane na Hugginge Face Spaces](https://huggingface.co/spaces/microsoft/phi-4-multimodal?WT.mc_id=aiml-137032-kinfeylo)
  - Primeri za računalniški vid
    - Primeri Phi-4 
      - [📓] [Uporaba modela Phi-4-multimodal za branje slik in ustvarjanje kode](./md/02.Application/04.Vision/Phi4/CreateFrontend/README.md) 
    - Primeri Phi-3 / 3.5
      -  [📓][Phi-3-vision – pretvorba besedila na sliki v besedilo](./md/02.Application/04.Vision/Phi3/E2E_Phi-3-vision-image-text-to-text-online-endpoint.ipynb)
      - [Phi-3-vision-ONNX](https://onnxruntime.ai/docs/genai/tutorials/phi3-v.html)
      - [📓][Vektorska predstavitev CLIP za Phi-3-vision](./md/02.Application/04.Vision/Phi3/E2E_Phi-3-vision-image-text-to-text-online-endpoint.ipynb)
      - [PREDSTAVITEV: Recikliranje s Phi-3](https://github.com/jennifermarsman/PhiRecycling/)
      - [Phi-3-vision – vizualni jezikovni pomočnik – s Phi3-Vision in OpenVINO](https://docs.openvino.ai/nightly/notebooks/phi-3-vision-with-output.html)
      - [Phi-3 Vision Nvidia NIM](./md/02.Application/04.Vision/Phi3/E2E_Nvidia_NIM_Vision.md)
      - [Phi-3 Vision OpenVino](./md/02.Application/04.Vision/Phi3/E2E_OpenVino_Phi3Vision.md)
      - [📓][Primer Phi-3.5 Vision z več sličicami ali slikami](./md/02.Application/04.Vision/Phi3/phi3-vision-demo.ipynb)
      - [Lokalni model ONNX Phi-3 Vision z uporabo Microsoft.ML.OnnxRuntime .NET](../../md/04.HOL/dotnet/src/LabsPhi303)
      - [Lokalni model ONNX Phi-3 Vision z menijem in uporabo Microsoft.ML.OnnxRuntime .NET](../../md/04.HOL/dotnet/src/LabsPhi304)

  - Primeri sklepanja in računalniškega vida
    - Phi-4-Reasoning-Vision-15B 
      - [📓] [Uporaba modela Phi-4-Reasoning-Vision-15B za zaznavanje nepravilnega prečkanja ceste](./md/02.Application/10.ReasoningVision/Phi_4_reasoning_vision_15b_Jaywalking.ipynb)
      - [📓] [Uporaba modela Phi-4-Reasoning-Vision-15B za reševanje matematičnih nalog](./md/02.Application/10.ReasoningVision/Phi_4_reasoning_vision_15b_Math.ipynb)
      - [📓] [Uporaba modela Phi-4-Reasoning-Vision-15B za zaznavanje uporabniškega vmesnika](./md/02.Application/10.ReasoningVision/Phi_4_reasoning_vision_15b_ui.ipynb)

  - Matematični primeri
    -  Primeri Phi-4-Mini-Flash-Reasoning-Instruct  [Matematična predstavitev z modelom Phi-4-Mini-Flash-Reasoning-Instruct](./md/02.Application/09.Math/MathDemo.ipynb)

  - Primeri za zvok
    - Primeri Phi-4 
      - [📓] [Pridobivanje prepisov zvočnih posnetkov z modelom Phi-4-multimodal](./md/02.Application/05.Audio/Phi4/Transciption/README.md)
      - [📓] [Zvočni primer Phi-4-multimodal](./md/02.Application/05.Audio/Phi4/Siri/demo.ipynb)
      - [📓] [Primer prevajanja govora z modelom Phi-4-multimodal](./md/02.Application/05.Audio/Phi4/Translate/demo.ipynb)
      - [Konzolna aplikacija .NET, ki uporablja Phi-4-multimodal Audio za analizo zvočne datoteke in ustvarjanje prepisa](../../md/04.HOL/dotnet/src/LabsPhi4-MultiModal-02Audio)

  - Primeri MOE
    - Primeri Phi-3 / 3.5
      - [📓] [Primer uporabe modelov Phi-3.5 Mixture of Experts (MoE) za družbena omrežja](./md/02.Application/06.MoE/Phi3/phi3_moe_demo.ipynb)
      - [📓] [Izdelava cevovoda generiranja z dopolnjevanjem iz virov (RAG) z NVIDIA NIM Phi-3 MOE, Azure AI Search in LlamaIndex](./md/02.Application/06.MoE/Phi3/azure-ai-search-nvidia-rag.ipynb)
      - 
  - Primeri klicanja funkcij
    - Primeri Phi-4 🆕
      -  [📓] [Uporaba klicanja funkcij z modelom Phi-4-mini](./md/02.Application/07.FunctionCalling/Phi4/FunctionCallingBasic/README.md)
      -  [📓] [Uporaba klicanja funkcij za ustvarjanje več agentov z modelom Phi-4-mini](./md/02.Application/07.FunctionCalling/Phi4/Multiagents/Phi_4_mini_multiagent.ipynb)
      -  [📓] [Uporaba klicanja funkcij z Ollama](./md/02.Application/07.FunctionCalling/Phi4/Ollama/ollama_functioncalling.ipynb)
      -  [📓] [Uporaba klicanja funkcij z ONNX](./md/02.Application/07.FunctionCalling/Phi4/ONNX/onnx_parallel_functioncalling.ipynb)
  - Primeri večmodalnega združevanja
    - Primeri Phi-4 🆕
      -  [📓] [Uporaba modela Phi-4-multimodal kot tehnološkega novinarja](./md/02.Application/08.Multimodel/Phi4/TechJournalist/phi_4_mm_audio_text_publish_news.ipynb)
      - [Konzolna aplikacija .NET, ki uporablja Phi-4-multimodal za analizo slik](../../md/04.HOL/dotnet/src/LabsPhi4-MultiModal-01Images)

- Primeri dodatnega učenja modelov Phi
  - [Scenariji dodatnega učenja](./md/03.FineTuning/FineTuning_Scenarios.md)
  - [Dodatno učenje v primerjavi z RAG](./md/03.FineTuning/FineTuning_vs_RAG.md)
  - [Z dodatnim učenjem naj Phi-3 postane strokovnjak za panogo](./md/03.FineTuning/LetPhi3gotoIndustriy.md)
  - [Dodatno učenje modela Phi-3 z AI Toolkit za VS Code](./md/03.FineTuning/Finetuning_VSCodeaitoolkit.md)
  - [Dodatno učenje modela Phi-3 z Azure Machine Learning Service](./md/03.FineTuning/Introduce_AzureML.md)
  - [Dodatno učenje modela Phi-3 z Lora](./md/03.FineTuning/FineTuning_Lora.md)
  - [Dodatno učenje modela Phi-3 z QLora](./md/03.FineTuning/FineTuning_Qlora.md)
  - [Dodatno učenje modela Phi-3 z Microsoft Foundry](./md/03.FineTuning/FineTuning_AIFoundry.md)
  - [Dodatno učenje modela Phi-3 z Azure ML CLI/SDK](./md/03.FineTuning/FineTuning_MLSDK.md)
  - [Dodatno učenje z Microsoft Olive](./md/03.FineTuning/FineTuning_MicrosoftOlive.md)
  - [Praktična delavnica dodatnega učenja z Microsoft Olive](./md/03.FineTuning/olive-lab/readme.md)
  - [Dodatno učenje modela Phi-3-vision z Weights and Bias](./md/03.FineTuning/FineTuning_Phi-3-visionWandB.md)
  - [Dodatno učenje modela Phi-3 z ogrodjem Apple MLX](./md/03.FineTuning/FineTuning_MLX.md)
  - [Dodatno učenje modela Phi-3-vision (uradna podpora)](./md/03.FineTuning/FineTuning_Vision.md)
  - [Dodatno učenje modela Phi-3 s Kaito AKS , Azure Containers(uradna podpora)](./md/03.FineTuning/FineTuning_Kaito.md)
  - [Dodatno učenje modelov Phi-3 in 3.5 Vision](https://github.com/2U1/Phi3-Vision-Finetune)

- Praktična delavnica
  - [Raziskovanje najsodobnejših modelov: LLM, SLM, lokalni razvoj in še več](https://github.com/microsoft/aitour-exploring-cutting-edge-models)
  - [Sprostitev potenciala NLP: dodatno učenje z Microsoft Olive](https://github.com/azure/Ignite_FineTuning_workshop)

- Znanstveni raziskovalni članki in publikacije
  - [Učbeniki so vse, kar potrebujete II: tehnično poročilo o phi-1.5](https://arxiv.org/abs/2309.05463)
  - [Tehnično poročilo o Phi-3: zelo zmogljiv jezikovni model lokalno na vašem telefonu](https://arxiv.org/abs/2404.14219)
  - [Tehnično poročilo o Phi-4](https://arxiv.org/abs/2412.08905)
  - [Tehnično poročilo o Phi-4-Mini: kompaktni, a zmogljivi večmodalni jezikovni modeli z mešanico LoRA](https://arxiv.org/abs/2503.01743)
  - [Optimizacija majhnih jezikovnih modelov za klicanje funkcij v vozilu](https://arxiv.org/abs/2501.02342)
  - [(WhyPHI) Dodatno učenje modela PHI-3 za odgovarjanje na vprašanja z več možnimi odgovori: metodologija, rezultati in izzivi](https://arxiv.org/abs/2501.01588)
  - [Tehnično poročilo o Phi-4-reasoning](https://www.microsoft.com/en-us/research/wp-content/uploads/2025/04/phi_4_reasoning.pdf)
  - [Tehnično poročilo o Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

## Uporaba modelov Phi

### Phi na Microsoft Foundry

Naučite se lahko uporabljati Microsoft Phi in graditi rešitve od začetka do konca na različnih napravah. Če želite sami preizkusiti Phi, začnite z raziskovanjem modelov in prilagajanjem Phi svojim scenarijem s katalogom [Microsoft Foundry Azure AI Model Catalog](https://aka.ms/phi3-azure-ai). Več lahko izveste v uvodu v [Microsoft Foundry](/md/02.QuickStart/AzureAIFoundry_QuickStart.md)

**Preizkusno okolje**
Vsak model ima namensko preizkusno okolje za testiranje [Azure AI Playground](https://aka.ms/try-phi3).

### Phi z OpenAI SDK

Ti primeri so prej uporabljali GitHub Models, ki je bil ukinjen julija 2026. Uporabite [hitri začetek za OpenAI SDK](/md/02.QuickStart/GitHubModel_QuickStart.md) z [Microsoft Foundry](#phi-on-microsoft-foundry) ali [Foundry Local](./md/01.Introduction/02/07.FoundryLocal.md). [Skupna nastavitev](./code/README-foundry.md) zajema preverjanje pristnosti z Entra ID in lokalno konfiguracijo.

### Phi na Hugging Face

Model lahko najdete tudi na [Hugging Face](https://huggingface.co/microsoft)

**Preizkusno okolje**
 [Preizkusno okolje Hugging Chat](https://huggingface.co/chat/models/microsoft/Phi-3-mini-4k-instruct)

 ## 🎒 Drugi tečaji

Naša ekipa pripravlja tudi druge tečaje! Oglejte si:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j za začetnike](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js za začetnike](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain za začetnike](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD za začetnike](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Umetna inteligenca na robu za začetnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za začetnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti umetne inteligence za začetnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativni umetni inteligenci
[![Generativna umetna inteligenca za začetnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Osnove učenja
[![Strojno učenje za začetnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Podatkovna znanost za začetnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Umetna inteligenca za začetnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetska varnost za začetnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Spletni razvoj za začetnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT za začetnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj XR za začetnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija Copilot
[![Copilot za programiranje v paru z umetno inteligenco](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Pustolovščina Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Odgovorna umetna inteligenca 

Microsoft si prizadeva strankam pomagati pri odgovorni uporabi naših izdelkov z umetno inteligenco, deliti pridobljeno znanje in graditi partnerstva, ki temeljijo na zaupanju, z orodji, kot so obvestila o preglednosti in ocene vplivov. Številni od teh virov so na voljo na [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoftov pristop k odgovorni umetni inteligenci temelji na naših načelih pravičnosti, zanesljivosti in varnosti, zasebnosti in zaščite, vključevanja, preglednosti in odgovornosti.

Obsežni modeli za naravni jezik, slike in govor – kot so tisti, uporabljeni v tem primeru – se lahko vedejo nepravično, nezanesljivo ali žaljivo in s tem povzročijo škodo. Za informacije o tveganjih in omejitvah si oglejte [obvestilo o preglednosti storitve Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text).

Priporočeni pristop za zmanjševanje teh tveganj je, da v svojo arhitekturo vključite varnostni sistem, ki lahko zazna in prepreči škodljivo vedenje. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) zagotavlja neodvisno raven zaščite, ki lahko zazna škodljivo vsebino, ki jo ustvarijo uporabniki ali umetna inteligenca, v aplikacijah in storitvah. Azure AI Content Safety vključuje API-je za besedilo in slike, ki omogočajo zaznavanje škodljive vsebine. V okolju Microsoft Foundry vam storitev Content Safety omogoča ogled, raziskovanje in preizkušanje vzorčne kode za zaznavanje škodljive vsebine v različnih modalnostih. Naslednja [dokumentacija za hiter začetek](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) vas vodi skozi pošiljanje zahtevkov storitvi.

Upoštevati je treba tudi splošno zmogljivost aplikacije. Pri aplikacijah z več modalnostmi in modeli zmogljivost pomeni, da sistem deluje tako, kot pričakujete vi in vaši uporabniki, vključno s tem, da ne ustvarja škodljivih rezultatov. Pomembno je oceniti zmogljivost celotne aplikacije z uporabo [ocenjevalnikov zmogljivosti in kakovosti ter tveganja in varnosti](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in). Ustvarite in ovrednotite lahko tudi z uporabo [ocenjevalnikov po meri](https://learn.microsoft.com/azure/ai-studio/how-to/develop/evaluate-sdk#custom-evaluators).

Aplikacijo umetne inteligence lahko ocenite v svojem razvojnem okolju z uporabo [Azure AI Evaluation SDK](https://microsoft.github.io/promptflow/index.html). Generacije vaše generativne aplikacije umetne inteligence se ob uporabi testnega nabora podatkov ali ciljnega nabora količinsko ovrednotijo z vgrajenimi ocenjevalniki ali ocenjevalniki po meri po vaši izbiri. Če želite začeti uporabljati azure ai evaluation sdk za ocenjevanje sistema, sledite [vodniku za hiter začetek](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Ko izvedete ocenjevanje, lahko [vizualizirate rezultate v Microsoft Foundry](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results). 

## Blagovne znamke

Ta projekt lahko vsebuje blagovne znamke ali logotipe projektov, izdelkov ali storitev. Dovoljena uporaba blagovnih znamk ali logotipov Microsoft mora biti skladna s [Microsoftovimi smernicami za blagovne znamke in identiteto znamke](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
Uporaba blagovnih znamk ali logotipov Microsoft v spremenjenih različicah tega projekta ne sme povzročiti zmede ali namigovati na Microsoftovo sponzorstvo. Za vsako uporabo blagovnih znamk ali logotipov tretjih oseb veljajo pravila teh tretjih oseb.

## Pomoč

Če se zataknete ali imate vprašanja o ustvarjanju aplikacij umetne inteligence, se pridružite:

[![Microsoft Foundry Discord](https://img.shields.io/badge/Discord-Microsoft_Foundry_Community_Discord-blue?style=for-the-badge&logo=discord&color=5865f2&logoColor=fff)](https://aka.ms/foundry/discord)

Če želite poslati povratne informacije o izdelku ali prijaviti napake med ustvarjanjem, obiščite:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->