# Visual Studio Code용 Phi 코딩 어시스턴트

텍스트나 차트 이미지에서 코드를 생성하는 Copilot Chat 참가자를 만듭니다. Microsoft Foundry Models는 기본 공급자이며 Microsoft Foundry Local는 선택적인 디바이스 공급자입니다.

이 샘플은 이전에 2026년 7월에 종료된 GitHub Models를 사용했습니다.

## 필수 구성 요소

Node.js 22 LTS, npm 및 GitHub Copilot Chat 액세스 권한이 있는 Visual Studio Code 1.102 이상을 설치합니다. 버전이 고정된 SDK에는 확장 호스트를 포함하여 Node.js 22가 필요합니다. `/help` 명령은 Copilot 모델을 사용하고 `/gen` 및 `/image` 명령은 선택한 Foundry 공급자를 사용합니다.

클라우드 추론에는 Azure 구독, Foundry 리소스와 프로젝트, 호환되는 텍스트 및 비전 모델 배포, Azure CLI 및 리소스에 대한 **Cognitive Services OpenAI User** 액세스가 필요합니다. 배포, RBAC, Entra ID 인증, 모델 대응 관계, 로컬 설치, 하드웨어 및 Codespaces 지침은 [공통 Foundry 설정](../../../../README-foundry.md)을 따릅니다.

## 구성 및 실행

1. 터미널에서 체크아웃의 이 폴더를 엽니다.

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. `.env`을 편집하여 리소스 엔드포인트와 배포 이름을 설정합니다. `MODEL_PROVIDER=foundry`와 `FOUNDRY_AUTH=entra`는 그대로 둡니다. 이 환경에서 `az login`로 로그인합니다. 디버거가 `.env`를 읽으므로 키는 VS Code 설정에 저장하지 않습니다. v1 엔드포인트에는 날짜가 지정된 API 버전 설정이 필요하지 않습니다.
3. VS Code에서 이 폴더를 엽니다. `npm run compile`을 실행한 다음 **F5**를 눌러 Extension Development Host를 시작합니다.
4. 새 창에서 Copilot Chat을 열고 `@phicoding /help`, `@phicoding /gen Write a Python sorting function` 및 `@phicoding /image https://YOUR-HOST/chart.png`를 사용해 봅니다. 민감하지 않은 샘플 데이터가 포함된 접근 가능한 PNG 또는 JPG URL을 사용합니다.

키 인증이 필요한 경우에만 무시된 `.env`에서 `FOUNDRY_AUTH=api-key`과 `FOUNDRY_API_KEY`를 명시적으로 설정합니다. 이 파일을 커밋하지 마세요.

## Foundry Local 사용

[로컬 설정](../../../../README-foundry.md#로컬-추론-설정)에 설명된 대로 CLI를 설치하고 카탈로그를 확인합니다. `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` 및 `foundry model list --loaded --verbose`를 실행합니다. `.env`를 업데이트합니다.

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT`과 모델 ID를 CLI 출력으로 바꾼 다음 Extension Development Host를 다시 시작합니다. Phi-4-mini는 텍스트 전용입니다. `/image`에는 `foundry model info` 출력에서 비전 지원이 확인되는 모델(사용 가능한 경우 `qwen3.5-9b` 등)을 로드하고 `FOUNDRY_LOCAL_VISION_MODEL`을 로드된 전체 ID로 설정합니다. 이 설정이 없으면 명령은 텍스트 모델이나 클라우드로 이미지를 보내는 대신 구성이 누락되었다고 보고합니다.

## 샘플 확인

```powershell
npm run test:unit
npm run lint
npm run package
```

단위 테스트는 모의 로컬 HTTP 엔드포인트와 모의 VS Code API를 사용하여 팩터리와 세 명령 처리기를 모두 테스트합니다. 이는 실제 모델 추론이나 Copilot 세션의 증거가 아닙니다. 생성된 출력을 확인하려면 배포 및 로컬 모델에 대해 위의 세 명령을 모두 수동으로 실행하세요. `/gen`와 `/image`은 코드를 반환하며 생성된 함수를 실행하지 않습니다.

[스크린샷 필요: Entra로 인증된 Foundry 구성 및 /gen 출력.]

[스크린샷 필요: Foundry Local 비전 모델 구성 및 /image 출력.]

## 구현 및 참고 자료

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts)에 명령과 프롬프트가 유지됩니다. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)는 공급자 선택, 자격 증명 및 모델 이름을 중앙에서 관리합니다. 이전 토큰 설정은 제거되었습니다.

[OpenAI SDK 마이그레이션 가이드](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 인증 참조](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI 참조](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) 및 [VS Code Chat API 설명서](https://code.visualstudio.com/api/extension-guides/chat)를 참조하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->