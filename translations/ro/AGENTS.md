# AGENTS.md

## Prezentarea generală a proiectului

PhiCookBook este un depozit cuprinzător de exemple practice, tutoriale și documentație pentru lucrul cu familia de modele lingvistice mici (SLM) Phi de la Microsoft. Depozitul prezintă diverse cazuri de utilizare, inclusiv inferență, ajustare fină, cuantizare, implementări RAG și aplicații multimodale pe diferite platforme și cadre de lucru.

**Tehnologii principale:**
- **Limbaje:** Python, C#/.NET, JavaScript/Node.js
- **Cadre de lucru:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platforme:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Tipuri de modele:** Phi-3, Phi-3.5, Phi-4 (variante text, viziune, multimodale, de raționament)

**Structura depozitului:**
- `/code/` - Exemple de cod funcționale și implementări demonstrative
- `/md/` - Documentație detaliată, tutoriale și ghiduri practice  
- `/translations/` - Traduceri în mai multe limbi (peste 50 de limbi printr-un flux de lucru automatizat)
- `/.devcontainer/` - Configurația containerului de dezvoltare (Python 3.12 cu Ollama)

## Configurarea mediului de dezvoltare

### Utilizarea GitHub Codespaces sau a containerelor de dezvoltare (recomandat)

1. Deschideți în GitHub Codespaces (cea mai rapidă opțiune):
   - Faceți clic pe insigna „Open in GitHub Codespaces” din README
   - Containerul se configurează automat cu Python 3.12 și Ollama cu Phi-3

2. Deschideți în containerele de dezvoltare VS Code:
   - Folosiți insigna „Open in Dev Containers” din README
   - Containerul necesită cel puțin 16 GB de memorie gazdă

### Configurare locală

**Cerințe preliminare:**
- Python 3.12 sau o versiune ulterioară
- SDK-ul .NET 8.0 (pentru exemplele C#)
- Node.js 18+ și npm (pentru exemplele JavaScript)
- Se recomandă minimum 16 GB de RAM

**Instalare:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Pentru exemplele Python:**
Accesați directoarele exemplelor respective și instalați dependențele:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Pentru exemplele .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Pentru exemplele JavaScript/Web:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organizarea depozitului

### Exemple de cod (`/code/`)

- **01.Introduce/** - Introduceri de bază și exemple pentru începători
- **03.Finetuning/** și **04.Finetuning/** - Exemple de ajustare fină prin diverse metode
- **03.Inference/** - Exemple de inferență pe diferite tipuri de hardware (AIPC, MLX)
- **06.E2E/** - Exemple de aplicații complete, de la un capăt la altul
- **07.Lab/** - Implementări experimentale/de laborator
- **08.RAG/** - Exemple de generare augmentată prin regăsire
- **09.UpdateSamples/** - Cele mai recente exemple actualizate

### Documentație (`/md/`)

- **01.Introduction/** - Ghiduri introductive, configurarea mediului, ghiduri pentru platforme
- **02.Application/** - Exemple de aplicații organizate după tip (Text, Code, Vision, Audio etc.)
- **02.QuickStart/** - Ghiduri de pornire rapidă pentru Microsoft Foundry și OpenAI SDK (`GitHubModel_QuickStart.md` a fost migrat după retragerea GitHub Models)
- **03.FineTuning/** - Documentație și tutoriale despre ajustarea fină
- **04.HOL/** - Laboratoare practice (include exemple .NET)

### Formate de fișiere

- **Notebook-uri Jupyter (`.ipynb`)** - Tutoriale Python interactive marcate cu 📓 în README
- **Scripturi Python (`.py`)** - Exemple Python independente
- **Proiecte C# (`.csproj`, `.sln`)** - Aplicații și exemple .NET
- **JavaScript (`.js`, `package.json`)** - Exemple bazate pe web și Node.js
- **Markdown (`.md`)** - Documentație și ghiduri

## Lucrul cu exemplele

### Rularea notebook-urilor Jupyter

Majoritatea exemplelor sunt furnizate sub formă de notebook-uri Jupyter:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Rularea scripturilor Python

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Rularea exemplelor .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Sau compilați întreaga soluție:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Rularea exemplelor JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testare

Acest depozit conține exemple de cod și tutoriale, nu un proiect software tradițional cu teste unitare. Validarea se face, de obicei, astfel:

1. **Rulați exemplele** - Fiecare exemplu ar trebui să ruleze fără erori
2. **Verificați rezultatele** - Asigurați-vă că răspunsurile modelului sunt adecvate
3. **Parcurgeți tutorialele** - Ghidurile pas cu pas ar trebui să funcționeze conform documentației

**Abordare uzuală pentru validare:**
- Testați rularea exemplelor în mediul țintă
- Verificați dacă dependențele se instalează corect
- Verificați dacă modelele se descarcă/încarcă fără probleme
- Confirmați că rezultatul așteptat corespunde documentației

## Stilul codului și convenții

### Recomandări generale

- Exemplele ar trebui să fie clare, bine comentate și educative
- Respectați convențiile specifice limbajului (PEP 8 pentru Python, standardele C# pentru .NET)
- Mențineți exemplele axate pe demonstrarea unor capabilități specifice ale modelelor Phi
- Includeți comentarii care explică conceptele-cheie și parametrii specifici modelului

### Standarde de documentare

**Formatarea URL-urilor:**
- Folosiți formatul `[text](../../url)` fără spații suplimentare
- Linkuri relative: folosiți `./` pentru directorul curent, `../` pentru directorul părinte
- Nu folosiți locale specifice unei țări în URL-uri (evitați `/en-us/`, `/en/`)

**Imagini:**
- Stocați toate imaginile în directorul `/imgs/`
- Folosiți nume descriptive cu caractere englezești, cifre și cratime
- Exemplu: `phi-3-architecture.png`

**Fișiere Markdown:**
- Indicați exemple funcționale reale din directorul `/code/`
- Mențineți documentația sincronizată cu modificările codului
- Folosiți emoji-ul 📓 pentru a marca linkurile către notebook-uri Jupyter în README

### Organizarea fișierelor

- Exemplele de cod din `/code/` sunt organizate după subiect/funcționalitate
- Documentația din `/md/` reflectă structura codului, atunci când este cazul
- Păstrați fișierele asociate (notebook-uri, scripturi, configurații) împreună în subdirectoare

## Recomandări pentru cererile de extragere

### Înainte de trimitere

1. **Creați un fork al depozitului** în contul dvs.
2. **Separați cererile de extragere după tip:**
   - Corectările de erori într-o singură cerere de extragere
   - Actualizările documentației într-o altă cerere
   - Exemplele noi în cereri de extragere separate
   - Corectările de greșeli de tipar pot fi combinate

3. **Gestionarea conflictelor de îmbinare:**
   - Actualizați ramura locală `main` înainte de a face modificări
   - Sincronizați-vă frecvent cu depozitul din amonte

4. **Cereri de extragere pentru traduceri:**
   - Trebuie să includă traduceri pentru TOATE fișierele din dosar
   - Păstrați o structură consecventă cu limba originală

### Verificări obligatorii

Cererile de extragere rulează automat fluxurile de lucru GitHub pentru a valida:

1. **Validarea căilor relative** - Toate linkurile interne trebuie să funcționeze
   - Testați linkurile local: Ctrl+clic în VS Code
   - Folosiți sugestiile de căi din VS Code (`./` sau `../`)

2. **Verificarea localei URL-urilor** - URL-urile web nu trebuie să conțină locale de țară
   - Eliminați `/en-us/`, `/en/` sau alte coduri de limbă
   - Folosiți URL-uri internaționale generice

3. **Verificarea URL-urilor nefuncționale** - Toate URL-urile trebuie să returneze codul de stare 200
   - Verificați dacă linkurile sunt accesibile înainte de trimitere
   - Notă: Unele erori pot fi cauzate de restricții de rețea

### Formatul titlului cererii de extragere

```
[component] Brief description
```

Exemple:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Tipare uzuale de dezvoltare

### Lucrul cu modelele Phi

**Încărcarea modelelor:**
- Exemplele folosesc diverse cadre de lucru: Transformers, ONNX Runtime, MLX, OpenVINO
- Modelele sunt de obicei descărcate de pe Hugging Face sau Azure ori rulate local cu Foundry Local
- Verificați compatibilitatea modelului cu hardware-ul dvs. (CPU, GPU, NPU)

**Tipare de inferență:**
- Generarea de text: Majoritatea exemplelor folosesc variante de chat/instrucțiuni
- Viziune: Phi-3-vision și Phi-4-multimodal pentru înțelegerea imaginilor
- Audio: Phi-4-multimodal acceptă intrări audio
- Raționament: Variantele Phi-4-reasoning pentru sarcini avansate de raționament

### Note specifice platformelor

**Microsoft Foundry:**
- Necesită un abonament Azure și chei API
- Consultați `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (retras):**
- GitHub Models a fost retras pe 30 iulie 2026, iar SDK-ul beta `azure-ai-inference` pe 26 august 2026; nu adăugați exemple noi care le folosesc
- Folosiți în schimb SDK-ul `openai` cu un endpoint Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) sau Foundry Local
- Consultați `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Inferență locală:**
- ONNX Runtime: inferență multiplatformă optimizată
- Ollama: gestionare ușoară a modelelor locale (preconfigurat în containerul de dezvoltare)
- Apple MLX: optimizat pentru Apple Silicon

## Depanare

### Probleme frecvente

**Probleme de memorie:**
- Modelele Phi necesită o cantitate considerabilă de RAM (în special variantele pentru viziune/multimodale)
- Folosiți modele cuantizate în medii cu resurse limitate
- Consultați `/md/01.Introduction/04/QuantifyingPhi.md`

**Conflicte între dependențe:**
- Exemplele Python pot avea cerințe specifice privind versiunile
- Folosiți medii virtuale pentru fiecare exemplu
- Verificați fișierele `requirements.txt` individuale

**Eșecuri la descărcarea modelelor:**
- Modelele mari pot depăși timpul de așteptare în cazul conexiunilor lente
- Luați în considerare utilizarea mediilor cloud (Codespaces, Azure)
- Verificați memoria cache Hugging Face: `~/.cache/huggingface/`

**Probleme cu proiectele .NET:**
- Asigurați-vă că SDK-ul .NET 8.0 este instalat
- Folosiți `dotnet restore` înainte de compilare
- Unele proiecte au configurații specifice pentru CUDA (Debug_Cuda)

**Exemple JavaScript/Web:**
- Folosiți Node.js 18+ pentru compatibilitate
- Goliți `node_modules` și reinstalați dacă problemele persistă
- Verificați consola browserului pentru probleme de compatibilitate cu WebGPU

### Obținerea ajutorului

- **Discord:** Alăturați-vă serverului Discord Microsoft Foundry Community
- **Probleme GitHub:** Raportați erori și probleme în depozit
- **Discuții GitHub:** Puneți întrebări și împărtășiți cunoștințe

## Informații suplimentare

### Inteligență artificială responsabilă

Toate utilizările modelelor Phi ar trebui să respecte principiile Microsoft privind inteligența artificială responsabilă:
- Echitate, fiabilitate, siguranță
- Confidențialitate și securitate  
- Incluziune, transparență, responsabilitate
- Folosiți Azure AI Content Safety pentru aplicațiile de producție
- Consultați `/md/01.Introduction/01/01.AISafety.md`

### Traduceri

- Peste 50 de limbi sunt acceptate printr-o acțiune GitHub automatizată
- Traducerile se află în directorul `/translations/`
- Întreținute prin fluxul de lucru co-op-translator
- Nu editați manual fișierele traduse (sunt generate automat)

### Contribuții

- Respectați recomandările din `CONTRIBUTING.md`
- Acceptați Acordul de licență pentru contribuitori (CLA)
- Respectați Codul de conduită Microsoft Open Source
- Nu includeți informații de securitate și acreditări în commit-uri

### Asistență pentru mai multe limbaje

Acesta este un depozit poliglot, cu exemple în:
- **Python** - Fluxuri de lucru ML/AI, notebook-uri Jupyter, ajustare fină
- **C#/.NET** - Aplicații pentru întreprinderi, integrare ONNX Runtime
- **JavaScript** - AI bazată pe web, inferență în browser cu WebGPU

Alegeți limbajul care se potrivește cel mai bine cazului dvs. de utilizare și mediului de implementare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->