# AGENTS.md

## 프로젝트 개요

PhiCookBook은 Microsoft Phi 계열 소형 언어 모델을 사용하기 위한 실습 예제, 튜토리얼, 문서를 담은 종합 쿡북 저장소입니다 (SLM)이 저장소는 다양한 플랫폼과 프레임워크에서 추론, 미세 조정, 양자화, RAG 구현, 멀티모달 애플리케이션 등 여러 사용 사례를 보여 줍니다.

**주요 기술:**
- **언어:** Python, C#/.NET, JavaScript/Node.js
- **프레임워크:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **플랫폼:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **모델 유형:** Phi-3, Phi-3.5, Phi-4 (텍스트, 비전, 멀티모달, 추론 변형)

**저장소 구조:**
- `/code/` - 작동하는 코드 예제 및 샘플 구현
- `/md/` - 상세 문서, 튜토리얼, 사용 방법 안내  
- `/translations/` - 다국어 번역 (자동화된 워크플로를 통해 50개 이상의 언어 지원)
- `/.devcontainer/` - 개발 컨테이너 구성 (Ollama가 포함된 Python 3.12)

## 개발 환경 설정

### GitHub Codespaces 또는 Dev Containers 사용 (권장)

1. GitHub Codespaces에서 열기 (가장 빠름):
   - README의 "GitHub Codespaces에서 열기" 배지를 클릭합니다
   - 컨테이너는 Python 3.12 및 Phi-3가 포함된 Ollama로 자동 구성됩니다

2. VS Code Dev Containers에서 열기:
   - README의 "Dev Containers에서 열기" 배지를 사용합니다
   - 컨테이너를 사용하려면 호스트 메모리가 최소 16GB 필요합니다

### 로컬 설정

**필수 조건:**
- Python 3.12 이상
- .NET 8.0 SDK (용# 예제)
- Node.js 18 이상 및 npm (JavaScript 예제용)
- 권장 최소 RAM: 16GB

**설치:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Python 예제의 경우:**
해당 예제 디렉터리로 이동하여 종속성을 설치합니다:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**.NET 예제의 경우:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**JavaScript/웹 예제:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## 저장소 구성

### 코드 예제 (`/code/`)

- **01.Introduce/** - 기본 소개 및 시작하기 샘플
- **03.Finetuning/** 및 **04.Finetuning/** - 다양한 방법을 사용한 미세 조정 예제
- **03.Inference/** - 다양한 하드웨어에서의 추론 예제 (AIPC, MLX)
- **06.E2E/** - 엔드투엔드 애플리케이션 샘플
- **07.Lab/** - 실험실/실험적 구현
- **08.RAG/** - 검색 증강 생성 샘플
- **09.UpdateSamples/** - 최신 업데이트 샘플

### 문서 (`/md/`)

- **01.Introduction/** - 소개 가이드, 환경 설정, 플랫폼 가이드
- **02.Application/** - 유형별로 구성된 애플리케이션 샘플 (텍스트, 코드, 비전, 오디오 등)
- **02.QuickStart/** - Microsoft Foundry 및 OpenAI SDK 빠른 시작 가이드 (`GitHubModel_QuickStart.md` GitHub Models가 종료된 후 이전되었습니다)
- **03.FineTuning/** - 미세 조정 문서 및 튜토리얼
- **04.HOL/** - 실습 랩 (.NET 예제 포함)

### 파일 형식

- **Jupyter 노트북 (`.ipynb`)** - README에서 📓로 표시된 대화형 Python 튜토리얼
- **Python 스크립트 (`.py`)** - 독립 실행형 Python 예제
- **C# 프로젝트 (`.csproj`, `.sln`)** - .NET 애플리케이션 및 샘플
- **JavaScript (`.js`, `package.json`)** - 웹 기반 및 Node.js 예제
- **Markdown (`.md`)** - 문서 및 가이드

## 예제 사용

### Jupyter 노트북 실행

대부분의 예제는 Jupyter 노트북으로 제공됩니다:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Python 스크립트 실행

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### .NET 예제 실행

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

또는 전체 솔루션을 빌드합니다:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### JavaScript 실행/웹 예제

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## 테스트

이 저장소에는 전통적인 단위 테스트를 갖춘 소프트웨어 프로젝트가 아니라 예제 코드와 튜토리얼이 포함되어 있습니다. 일반적으로 다음과 같은 방법으로 검증합니다:

1. **예제 실행** - 각 예제가 오류 없이 실행되어야 합니다
2. **출력 확인** - 모델 응답이 적절한지 확인합니다
3. **튜토리얼 진행** - 단계별 안내가 문서에 설명된 대로 작동해야 합니다

**일반적인 검증 방법:**
- 대상 환경에서 예제 실행 테스트
- 종속성이 올바르게 설치되는지 확인
- 모델 다운로드가/성공적으로 로드되는지 확인
- 예상 동작이 문서와 일치하는지 확인

## 코드 스타일 및 규칙

### 일반 지침

- 예제는 이해하기 쉽고 주석이 충분하며 교육적이어야 합니다
- 언어별 규칙을 따릅니다 (Python의 PEP 8, C# .NET 표준)
- 특정 Phi 모델 기능을 보여 주는 데 초점을 맞춰 예제를 구성합니다
- 핵심 개념과 모델별 매개변수를 설명하는 주석을 포함합니다

### 문서 작성 표준

**URL 형식:**
- 사용 `[text](../../url)` 불필요한 공백이 없는 형식
- 상대 링크: 사용 `./` 현재 디렉터리용 `../` 상위 디렉터리용
- URL에 특정 국가 로캘을 사용하지 않습니다 (피합니다 `/en-us/`, `/en/`)

**이미지:**
- 모든 이미지를 다음 디렉터리에 저장합니다 `/imgs/` 디렉터리
- 영문자, 숫자, 대시를 사용하여 알기 쉬운 이름을 지정합니다
- 예: `phi-3-architecture.png`

**Markdown 파일:**
- 실제로 작동하는 예제를 다음 디렉터리에 참조합니다 `/code/` 디렉터리
- 문서를 코드 변경 사항과 동기화합니다
- README에서 Jupyter 노트북 링크를 표시할 때 📓 이모지를 사용합니다

### 파일 구성

- 코드 예제를 다음 위치에 둡니다 `/code/` 주제별로 구성합니다/기능
- 문서는 다음 위치에 둡니다 `/md/` 가능한 경우 코드 구조와 동일하게 구성합니다
- 관련 파일을 함께 (노트북, 스크립트, 구성 파일) 하위 디렉터리에 정리합니다

## 풀 리퀘스트 지침

### 제출 전 확인 사항

1. **저장소를 포크합니다** 내 계정으로
2. **유형별로 PR을 분리합니다:**
   - 버그 수정은 별도의 PR로 제출합니다
   - 문서 업데이트는 다른 PR로 제출합니다
   - 새 예제는 별도의 PR로 제출합니다
   - 오타 수정은 함께 제출할 수 있습니다

3. **병합 충돌 처리:**
   - 변경하기 전에 로컬 `main` 브랜치를 업데이트합니다
   - 업스트림과 자주 동기화합니다

4. **번역 PR:**
   - 폴더 내 모든 파일의 번역을 포함해야 합니다
   - 원본 언어와 일관된 구조를 유지합니다

### 필수 검사

PR 제출 시 GitHub 워크플로가 자동으로 실행되어 다음을 검증합니다:

1. **상대 경로 검증** - 모든 내부 링크가 작동해야 합니다
   - 로컬에서 링크 테스트: VS Code에서 Ctrl+클릭
   - VS Code의 경로 제안을 사용합니다 (`./` 또는 `../`)

2. **URL 로캘 확인** - 웹 URL에 국가 로캘이 포함되면 안 됩니다
   - 제거합니다 `/en-us/`, `/en/`또는 다른 언어 코드
   - 국제적으로 통용되는 일반 URL을 사용합니다

3. **끊어진 URL 확인** - 모든 URL이 상태 코드 200을 반환해야 합니다
   - 제출 전에 링크에 접근할 수 있는지 확인합니다
   - 참고: 일부 실패는 네트워크 제한으로 인해 발생할 수 있습니다

### PR 제목 형식

```
[component] Brief description
```

예:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## 일반적인 개발 패턴

### Phi 모델 사용

**모델 로드:**
- 예제에서는 Transformers, ONNX Runtime, MLX, OpenVINO 등 다양한 프레임워크를 사용합니다
- 일반적으로 Hugging Face 또는 Azure에서 모델을 다운로드하거나 Foundry Local을 사용하여 로컬에서 실행합니다
- 하드웨어와 모델의 호환성을 확인합니다 (CPU, GPU, NPU)

**추론 패턴:**
- 텍스트 생성: 대부분의 예제는 채팅/인스트럭트 변형을 사용합니다
- 비전: 이미지 이해에는 Phi-3-vision 및 Phi-4-multimodal을 사용합니다
- 오디오: Phi-4-multimodal은 오디오 입력을 지원합니다
- 추론: 고급 추론 작업에는 Phi-4-reasoning 변형을 사용합니다

### 플랫폼별 참고 사항

**Microsoft Foundry:**
- Azure 구독 및 API 키가 필요합니다
- 참조 `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (종료됨):**
- GitHub Models는 2026년 7월 30일에 종료되었고, `azure-ai-inference` 베타 SDK는 2026년 8월 26일에 종료되었습니다. 이를 사용하는 새 샘플을 추가하지 마세요
- 사용 `openai` Microsoft Foundry가 포함된 SDK (`https://<resource>.openai.azure.com/openai/v1/`) 또는 대신 Foundry Local 엔드포인트
- 참조 `/md/02.QuickStart/GitHubModel_QuickStart.md`

**로컬 추론:**
- ONNX Runtime: 크로스 플랫폼 최적화 추론
- Ollama: 간편한 로컬 모델 관리 (개발 컨테이너에 사전 구성됨)
- Apple MLX: Apple Silicon에 최적화됨

## 문제 해결

### 일반적인 문제

**메모리 문제:**
- Phi 모델에는 상당한 RAM이 필요합니다 (특히 비전/멀티모달 변형의 경우)
- 리소스가 제한된 환경에서는 양자화된 모델을 사용합니다
- 참조 `/md/01.Introduction/04/QuantifyingPhi.md`

**종속성 충돌:**
- Python 예제에는 특정 버전 요구 사항이 있을 수 있습니다
- 각 예제마다 가상 환경을 사용합니다
- 개별 `requirements.txt` 파일을 확인합니다

**모델 다운로드 실패:**
- 연결 속도가 느리면 대용량 모델의 다운로드가 시간 초과될 수 있습니다
- 클라우드 환경 사용을 고려합니다 (Codespaces, Azure)
- Hugging Face 캐시 확인: `~/.cache/huggingface/`

**..NET 프로젝트 문제:**
- .NET 8.0 SDK가 설치되어 있는지 확인합니다
- 사용 `dotnet restore` 빌드하기 전에
- 일부 프로젝트에는 CUDA 전용 구성이 있습니다 (Debug_Cuda)

**JavaScript/웹 예제:**
- 호환성을 위해 Node.js 18 이상을 사용합니다
- 지웁니다 `node_modules` 문제가 지속되면 다시 설치합니다
- WebGPU 호환성 문제는 브라우저 콘솔에서 확인합니다

### 도움 받기

- **Discord:** Microsoft Foundry 커뮤니티 Discord에 참여하세요
- **GitHub 이슈:** 저장소의 버그 및 문제를 보고하세요
- **GitHub 토론:** 질문하고 지식을 공유하세요

## 추가 정보

### 책임 있는 AI

모든 Phi 모델 사용은 Microsoft의 책임 있는 AI 원칙을 따라야 합니다:
- 공정성, 신뢰성, 안전성
- 개인정보 보호 및 보안  
- 포용성, 투명성, 책임성
- 프로덕션 애플리케이션에는 Azure AI Content Safety를 사용합니다
- 참조 `/md/01.Introduction/01/01.AISafety.md`

### 번역

- 자동화된 GitHub Action으로 50개 이상의 언어 지원
- 번역은 다음 위치에 있습니다 `/translations/` 디렉터리
- co-op-translator 워크플로에서 관리합니다
- 번역된 파일을 직접 수정하지 마세요 (자동 생성됨)

### 기여

- 다음의 지침을 따릅니다 `CONTRIBUTING.md`
- 기여자 사용권 계약에 동의합니다 (CLA)
- Microsoft 오픈 소스 행동 강령을 준수합니다
- 보안 정보와 자격 증명을 커밋에 포함하지 않습니다

### 다국어 지원

이 저장소는 다음 언어로 된 예제를 포함하는 다언어 저장소입니다:
- **Python** - ML/AI 워크플로, Jupyter 노트북, 미세 조정
- **C#/.NET** - 엔터프라이즈 애플리케이션, ONNX Runtime 통합
- **JavaScript** - 웹 기반 AI, WebGPU를 사용한 브라우저 추론

사용 사례와 배포 대상에 가장 적합한 언어를 선택하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->