# Phi와 Microsoft Foundry를 사용하여 Visual Studio Code Copilot Chat 에이전트 만들기

자연어 프롬프트나 차트 이미지에서 코드를 생성하는 참가자 `@phicoding`로 Copilot Chat을 확장합니다. 클라우드 추론에는 Microsoft Foundry Models를, 디바이스 추론에는 Microsoft Foundry Local을 사용합니다.

이 샘플은 이전에 2026년 7월에 종료된 GitHub Models를 사용했습니다.

## 명령 살펴보기

| 명령 | 동작 |
|---|---|
| `@phicoding /help` | VS Code Copilot 언어 모델 API를 통해 어시스턴트를 소개합니다. Copilot 액세스가 필요합니다. |
| `@phicoding /gen <prompt>` | 구성된 텍스트 모델을 사용하여 코드를 생성합니다. |
| `@phicoding /image <url>` | 비전 지원 모델과 PNG 또는 JPG URL을 사용하여 차트를 재현하는 코드를 생성합니다. |

참가자 등록, 프롬프트 및 생성 매개 변수는 [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts)에 유지됩니다. 이 명령은 실행 가능한 도구 호출이 아닌 생성된 텍스트를 반환합니다. 생성된 코드는 실행하기 전에 검토하세요.

## 모델 설정

[Foundry 설정 및 모델 대응 관계](../../../../code/README-foundry.md)를 따릅니다. 클라우드 필수 구성 요소는 Azure 구독, Foundry 리소스와 프로젝트, 호환되는 텍스트 및 이미지 모델 배포, OpenAI v1 엔드포인트를 위한 리소스의 **Cognitive Services OpenAI User** 액세스입니다. `az login`로 로그인합니다. Entra ID가 기본값이며 API 키는 명시적인 대체 방법입니다.

이전 `Phi-3.5-mini-instruct` 모델은 `Phi-4-mini-instruct`와 같은 텍스트 배포에 대응합니다. 이전 `Phi-3.5-vision-instruct`은 `Phi-4-multimodal-instruct`와 같은 이미지 지원 배포에 대응합니다. 선택한 배포의 지역별 가용성과 v1 엔드포인트 지원 여부를 확인하세요. 구성 값은 공급자 접두사가 붙은 모델 ID가 아니라 배포 이름입니다.

로컬에서 사용하려면 Foundry Local을 설치하고 카탈로그를 확인합니다. 텍스트에는 `foundry model load phi-4-mini`부터 시작합니다. 이미지에는 사용 가능한 경우 `qwen3.5-9b`처럼 비전 지원이 명시된 모델을 선택합니다. 하드웨어 및 다운로드 요구 사항은 공통 설정에 설명되어 있습니다. `/image` 대신 텍스트 전용 모델을 사용하지 마세요.

## 확장 프로그램 실행

1. 이 리포지토리를 복제하고 Visual Studio Code에서 [확장 프로그램 폴더](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/)를 엽니다.
2. Node.js 22 LTS와 npm을 설치합니다. 확장 프로그램 폴더에서 `npm ci`을 실행합니다.
3. `.env.sample`을 `.env`로 복사합니다. `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` 및 `FOUNDRY_VISION_DEPLOYMENT`를 설정하거나 `MODEL_PROVIDER=foundry-local`를 선택하고 로컬 엔드포인트와 로드된 전체 모델 ID를 구성합니다.
4. `npm run compile`을 실행한 다음 **F5**를 누릅니다. 확장 개발 호스트에서 Copilot Chat을 열고 위의 세 명령을 사용해 봅니다.

[샘플 README](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md)에 전체 구성 및 검증 단계가 나와 있습니다. 디버거는 무시된 `.env`를 읽으며 이제 비밀은 VS Code 설정에 넣지 않습니다.

## 클라이언트 이해하기

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)는 단일 공급자 팩터리입니다. 클라우드 추론에 OpenAI SDK와 `DefaultAzureCredential` 및 갱신 가능한 토큰 공급자를 사용합니다. 로컬 추론은 루프백 OpenAI 호환 엔드포인트를 사용하며 클라우드 자격 증명을 사용하지 않습니다. 팩터리는 설정이 누락된 경우 요청을 거부하며 공급자 간에 자동으로 전환하지 않습니다.

v1 클라우드 엔드포인트는 `/openai/v1/`로 끝나며 날짜가 지정된 `api-version` 매개 변수가 필요하지 않습니다. [공식 마이그레이션 가이드](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)와 [v1 인증 참조](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)를 참조하세요.

관련 Python 데모를 사용해 보세요.

- [프롬프트에서 코드 생성](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [차트 이미지에서 코드 생성](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## 스크린샷 및 참고 자료

이전 공급자의 스크린샷은 더 이상 설정을 설명하지 않으므로 여기에 표시하지 않습니다.

[스크린샷 필요: Foundry 배포 엔드포인트와 Entra로 인증된 확장 프로그램 구성.]

[스크린샷 필요: 확장 개발 호스트의 @phicoding /help 및 /gen.]

[스크린샷 필요: 비전 지원 Foundry Local 모델을 사용하는 @phicoding /image.]

- [Foundry Local CLI 참조](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [VS Code 확장 프로그램 만들기](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->