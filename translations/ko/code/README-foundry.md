# Microsoft Foundry로 마이그레이션된 Phi 샘플 실행

이 샘플은 기본적으로 OpenAI SDK와 Microsoft Foundry Models를 사용하거나 디바이스에서 Microsoft Foundry Local을 사용합니다. 이 샘플 모음은 이전에 2026년 7월에 종료된 GitHub Models를 사용했습니다.

## 클라우드 추론 설정

1. Azure 구독을 사용하여 [Microsoft Foundry](https://ai.azure.com)에서 리소스와 프로젝트를 만듭니다. [Foundry 모델 배포](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models)에 따라 채팅 모델을 배포합니다. 비전 예제를 위해 이미지 처리 모델도 배포합니다.
2. [v1 필수 구성 요소](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)에 설명된 대로 리소스 관리자에게 OpenAI v1 엔드포인트의 리소스에 대한 **Cognitive Services OpenAI User** 권한을 사용자 ID에 부여하도록 요청합니다. 프로젝트 액세스만으로는 리소스 수준 추론을 수행할 수 없습니다.
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)를 설치하고 `az login`로 로그인합니다. `az account set --subscription <subscription-id>`을 사용하여 리소스가 포함된 구독을 선택합니다.
4. 배포 세부 정보에서 리소스의 OpenAI 호환 엔드포인트를 복사합니다. 프로젝트 URL이나 레거시 추론 엔드포인트가 아닌 `https://<resource>.openai.azure.com/openai/v1/` 또는 `https://<resource>.services.ai.azure.com/openai/v1/`를 사용합니다.
5. 노트북 서버 또는 VS Code를 시작할 터미널에서 다음 변수를 설정합니다. 자리 표시자를 리소스 및 배포 이름으로 바꿉니다.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

bash에서는 동일한 변수에 `export NAME="value"`를 사용합니다. 도우미는 `DefaultAzureCredential`와 `https://ai.azure.com/.default`를 사용하는 갱신 가능한 토큰 공급자를 사용합니다. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)는 URL에 버전을 포함하므로 날짜가 지정된 `api-version` 쿼리 매개 변수가 필요하지 않습니다.

환경에서 키가 필요한 경우 `FOUNDRY_AUTH=api-key`를 명시적으로 설정하고 프로세스 환경 또는 비밀 저장소를 통해 `FOUNDRY_API_KEY`를 제공합니다. 키가 있어도 Entra ID보다 자동으로 우선하지 않습니다. VS Code 설정, 노트북, 출력 셀 또는 소스 제어에 키를 넣지 마세요. [환경 템플릿](../../../code/.env.sample)에는 자리 표시자만 포함됩니다. Python은 프로세스 변수를 읽으며 `.env` 파일을 자동으로 읽지 않습니다.

## 동등한 모델 선택

배포 이름은 카탈로그 ID가 아니라 사용자가 선택한 이름입니다. 가용성과 배포 유형은 지역에 따라 다릅니다. 샘플을 실행하기 전에 선택한 배포가 v1 Chat Completions API를 제공하는지 확인합니다.

| 이전 모델 | 구성할 클라우드 배포 | 로컬 선택 항목 |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` 배포 또는 지원되는 동등한 텍스트 채팅 모델 | `phi-4-mini` 별칭 |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` 배포 또는 지원되는 동등한 이미지 입력 모델 | 비전 지원이 표시된 경우 `qwen3.5-9b` 등 명시적으로 구성한 비전 모델 |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | 해당 추론 모델의 배포 | 카탈로그의 추론 모델. `phi-4-mini`는 지시 수행 기준 모델일 뿐 동등한 추론 모델을 대체하지 못합니다 |

[Microsoft 모델 카탈로그](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft)에 Phi의 입력 기능이 설명되어 있습니다. 텍스트 전용 모델은 비전 모델을 대체할 수 없습니다. Copilot 샘플에는 함수 호출 도구가 없습니다. `/gen`와 `/image`은 채팅 요청을 보내고 `/help`는 계속 VS Code Copilot 언어 모델 API를 사용합니다.

> [!IMPORTANT]
> 워크숍을 준비하기 전에 [모델 사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community)을 확인하세요. 2026년 12월 4일 확인 기준으로 나열된 Phi-4 클라우드 제품은 2027년 1월 17일에 사용 중단될 예정입니다. 이 대응 관계는 현재 기능을 설명하며 무기한 가용성을 보장하지 않습니다. 권장되는 Managed Compute 대체 항목은 이 팩터리에서 그대로 사용할 수 있는 리소스 v1 엔드포인트가 아닙니다. 사용 가능한 호환 클라우드 배포를 선택하거나 Foundry Local을 사용하고 워크숍 전에 모델 기능을 다시 확인하세요.

## 로컬 추론 설정

[Foundry Local CLI 참조](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)를 따릅니다. Windows에서는 `winget install Microsoft.FoundryLocal`로 설치한 다음 터미널을 다시 엽니다. macOS Apple Silicon에서는 `brew tap microsoft/foundrylocal`을 실행한 다음 `brew install foundrylocal`를 실행합니다.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

또는 `foundry run phi-4-mini`로 대화형 채팅을 다운로드하고 시작할 수 있습니다. 현재 CLI는 서버 추론에 `foundry model load`를 사용하며 `foundry model run` 명령은 없습니다. 별칭을 OpenAI SDK에 전달하는 대신 공개 API URL과 버전 접미사를 포함한 로드된 전체 모델 ID를 복사합니다.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

엔드포인트는 루프백 HTTP여야 합니다. 로컬 요청은 더미 SDK 키를 사용하며 클라우드 자격 증명을 보내거나 자동으로 클라우드로 대체하지 않습니다. 로컬 모델 추론에는 Azure 구독이 필요하지 않습니다.

`/image` 또는 비전 노트북의 경우 먼저 `foundry model info qwen3.5-9b`를 확인합니다. 카탈로그에 비전 지원이 표시되고 하드웨어에서 로드할 수 있다면 `foundry model load qwen3.5-9b`을 실행하고 `FOUNDRY_LOCAL_VISION_MODEL`를 로드된 전체 ID로 설정합니다. 이 변수가 없으면 이미지 요청은 구성 오류로 실패합니다. 텍스트 전용 Phi 모델은 이미지 이해 기능을 대체할 수 없습니다.

### 하드웨어

지원되는 Windows x64/Arm64 또는 macOS Apple Silicon 디바이스를 사용합니다. 호환되는 CPU 변형에는 전용 GPU나 NPU가 필요하지 않습니다. [Foundry Local 필수 구성 요소](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)를 참조하세요.

이 워크숍에서는 **시스템 RAM 16GB**와 선택한 모델 및 런타임에 충분한 디스크 여유 공간을 권장합니다. 이는 샘플에 대한 권장 사항이며 제조업체가 인증한 최소 요구 사항이 아닙니다. 확인한 카탈로그에서 Phi-4-mini CPU 다운로드는 약 4.8GB, Qwen3.5-9B CUDA 다운로드는 약 7GB입니다. 더 작은 텍스트 전용 스모크 테스트를 위한 `qwen2.5-0.5b-instruct-generic-cpu:4` 변형은 약 822MB이며 GPU 드라이버에 의존하지 않지만 Phi 또는 동등한 추론 품질을 제공하지 않습니다. 다운로드 크기는 최대 RAM 또는 VRAM 사용량이 아닙니다. 컨텍스트 길이, 이미지 입력 및 실행 공급자에 따라 추가 리소스가 필요합니다. 공식 페이지에는 모든 모델에 적용되는 최소 요구 사항이 명시되어 있지 않으므로 `foundry model info <alias>`를 확인하고 대상 하드웨어에서 로드를 검증하세요.

Qwen3.5-9B CUDA 변형은 검증 컴퓨터에 로드되었지만 추론 시 cuDNN Flash Attention 오류가 발생했습니다. 약 1GB의 더 작은 `qwen3.5-0.8b-generic-cpu:3` 대안은 텍스트를 반환했지만 인라인 이미지 데이터와 확장 프로그램의 이미지 URL 요청 모두에서 이미지가 제공되지 않았다고 응답했습니다. 설치된 Foundry Local 런타임에서 두 비전 경로 모두 통과하지 못했습니다. 대상 런타임에서 로컬 이미지 이해를 검증할 때까지 비전 실습에는 검증된 이미지 지원 클라우드 배포를 사용하세요. 모델 로드 성공이나 HTTP 200 응답만으로 이미지 이해가 확인되는 것은 아닙니다.

## Python 노트북 실행

리포지토리 루트에서 Python 3.12 이상 가상 환경을 만든 다음 버전이 고정된 추론 종속성을 설치합니다.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS 또는 Linux에서는 `source .venv/bin/activate`로 활성화합니다. 노트북 서버를 시작하기 전에 공급자 변수를 설정합니다. 이 체크아웃에서 노트북을 열고 해당 환경의 커널을 선택합니다. 마이그레이션된 각 노트북은 현재 작업 디렉터리에서 [foundry_client.py](../../../code/foundry_client.py)를 찾으므로 해당 디렉터리는 체크아웃 내부에 있어야 합니다. 셀을 순서대로 실행합니다. 필요한 경우 노트북의 설정 셀이 버전이 고정된 추가 패키지를 설치합니다.

생성된 코드를 실행하기 전에 검토하세요. 특히 비전 데모의 `exec` 셀을 확인하세요. 샌드박스에서 실행되지 않습니다.

리포지토리 루트에서 오프라인 팩터리 및 RAG 회귀 검사를 실행하려면 다음을 수행합니다.

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

이 검사는 클라우드 추론과 검색에 모의 객체를 사용합니다. 실제 배포 또는 인덱스 실습을 대체하지는 않습니다.

## Codespaces 및 지속적인 통합

리포지토리 devcontainer는 Python을 제공하지만 모든 확장 개발 도구를 제공하지는 않습니다. TypeScript 샘플을 사용하려면 먼저 개발 환경에 Node.js 22 LTS와 Azure CLI를 설치합니다. Codespaces 내에서 `az login`로 로그인하고 동일한 비밀이 아닌 엔드포인트 및 배포 변수를 구성합니다. 클라우드 추론에는 Azure 요금이 발생하며 Codespaces는 무료 모델 추론을 제공하지 않습니다.

Foundry Local은 브라우저를 사용하는 컴퓨터가 아니라 확장 프로그램 또는 노트북 커널을 호스팅하는 컴퓨터에서 실행됩니다. Codespace의 `localhost`가 노트북 컴퓨터에서 실행되는 모델을 가리키도록 설정하지 마세요. 디바이스에서 실행하려면 지원되는 로컬 운영 체제를 사용합니다.

모델 비밀이 필요한 샘플 워크플로는 없습니다. 무인 클라우드 테스트에는 적절한 RBAC와 환경 구성을 갖춘 페더레이션 워크로드 ID를 사용하고 개인 액세스 토큰을 도입하지 마세요. 오프라인 테스트와 명시적으로 선택한 유료 라이브 테스트를 분리하세요.

## 공식 API 참조

| 항목 | 확인한 참조 자료 |
|---|---|
| OpenAI SDK 마이그레이션, Python 및 JavaScript 패키지 | [마이그레이션 가이드](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| 엔드포인트, 버전 관리, 토큰 범위 및 RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi 배포 이름 및 리소스 v1 사용 | [Azure CLI 또는 Bicep으로 모델 배포](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| 현재 클라우드 제품 수명 주기 | [모델 사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` 및 JavaScript 클라이언트 | [지원되는 언어](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` 설치, 모델 로드, ID 및 로컬 API | [CLI 참조](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python 클라이언트 팩터리 및 집중 검사 | [구현](../../../code/foundry_client.py), [테스트](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->