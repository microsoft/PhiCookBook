# Microsoft Foundry 및 OpenAI SDK를 사용한 Phi 빠른 시작

Microsoft Foundry Models로 기본 채팅, 여러 턴의 채팅 및 스트리밍 요청을 수행하거나 디바이스에서 Microsoft Foundry Local을 사용합니다.

이 샘플은 이전에 2026년 7월에 종료된 GitHub Models를 사용했습니다.

## 공급자 설정

먼저 [공통 Foundry 설정](../../code/README-foundry.md)을 완료합니다. 여기에는 Azure 구독 및 프로젝트 필수 구성 요소, 배포, **Cognitive Services OpenAI User** RBAC, `az login`, 로컬 설치 및 하드웨어가 포함됩니다. 예제를 시작하기 전에 프로세스 환경에서 `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` 및 배포 변수를 설정합니다.

클라우드 추론에는 `/openai/v1/` 리소스 엔드포인트를 사용합니다. API 버전은 URL에 포함되므로 날짜가 지정된 `api-version` 쿼리 매개 변수를 추가하지 마세요. 로컬 추론에는 CLI에서 공개 `/v1/` 엔드포인트와 로드된 전체 모델 ID를 복사합니다.

## Python

리포지토리 루트에서 버전이 고정된 종속성을 설치하고 공통 도우미를 가져올 수 있도록 설정합니다.

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash에서는 `export PYTHONPATH="$PWD/code"`를 사용합니다. 각 코드 조각을 `sample.py`로 저장하고 이 터미널에서 `python sample.py`을 실행합니다.

### 기본 요청 수행

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### 대화 이어가기

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### 응답 스트리밍

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript 및 TypeScript

동일한 공급자 선택 및 인증을 위해 테스트된 [TypeScript 클라이언트 팩터리](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)를 사용합니다. [확장 프로그램 폴더](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)에서 다음을 실행합니다.

```powershell
npm ci
npm run compile-tests
```

이 JavaScript 예제를 해당 폴더에 `sample.cjs`로 저장하고 환경 변수를 구성한 터미널에서 `node sample.cjs`를 실행합니다.

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

팩터리는 버전이 고정된 `openai` 및 `@azure/identity` 패키지를 사용합니다. VS Code 디버거 외부에서는 `.env`를 자동으로 로드하지 않습니다. 전체 Copilot Chat 참가자를 실행하려면 [확장 프로그램 README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md)를 참조하세요.

## REST

클라우드 추론에는 기본적으로 수명이 짧은 Entra 토큰을 사용합니다. Azure CLI를 설치하고 로그인한 bash에서 다음을 실행합니다.

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

여러 턴의 채팅에는 Python 예제와 같이 대화의 사용자 및 어시스턴트 메시지를 보냅니다. 스트리밍하려면 JSON 본문에 `"stream": true`을 추가하고 `curl --no-buffer`를 사용합니다.

명시적인 API 키 대체 방식을 사용하려면 전달자 헤더를 `-H "api-key: $FOUNDRY_API_KEY"`로 바꿉니다. 토큰을 출력하거나 셸 추적을 활성화하지 마세요. 로컬 추론에는 `FOUNDRY_LOCAL_ENDPOINT`와 `FOUNDRY_LOCAL_MODEL`를 사용하고 인증 헤더를 완전히 생략합니다.

## 책임 있는 사용 및 참고 자료

모델 출력은 정확하지 않을 수 있습니다. 생성된 콘텐츠를 검토하고 요구 사항에 맞게 클라우드 배포의 콘텐츠 필터를 구성하세요.

- [현재 OpenAI SDK 마이그레이션 패턴](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [엔드포인트, 버전 관리, 토큰 범위 및 RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI 토큰 명령](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local 명령](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->