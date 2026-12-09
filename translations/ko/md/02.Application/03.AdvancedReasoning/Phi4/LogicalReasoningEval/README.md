# Phi-4-mini-reasoning를 사용한 연역 및 가추 추론 평가

설정 명령을 실행하기 전에 [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py)와 [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt)를 다운로드하여 두 파일을 노트북과 같은 폴더에 저장하세요. 이 폴더를 노트북 커널의 작업 디렉터리로 사용하세요.

이 샘플은 Phi-4-mini-reasoning가 수학이 아닌 **논리** 추론을 얼마나 잘 수행하는지 측정하고 *어디서* 실패하는지 확인하는 방법을 보여줍니다. 합성 사실과 규칙으로 만든 두 가지 소규모 공개 벤치마크를 사용합니다.

| 작업 | 질문 | 데이터 세트 |
|---|---|---|
| **연역** | 주어진 사실과 규칙에서 명제는 참인가요, 거짓인가요? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), 깊이 2-5 (MIT) |
| **가추** | 사실과 규칙, 그리고 그로부터 도출되지 않는 관찰이 주어졌을 때 이를 설명하는 누락된 사실 하나는 무엇인가요? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* 분할 (MIT) |

평가 코드는 모든 **OpenAI 호환 엔드포인트**와 통신하므로 [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM 또는 Microsoft Foundry 배포에서 수정 없이 실행됩니다.

## 파일

| 파일 | 기능 |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 단계별 안내: 엔드포인트 선택, 데이터 로드, 실행, 정확도 세부 결과 및 오류 확인 (항목 80개, GPU 한 개에서 몇 분) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | 데이터 로드, 프롬프트, 답변 구문 분석, 채점 및 오류 분류. 더 큰 실행을 위한 명령줄 도구도 제공 |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## 빠른 시작

`reasoning_eval.py`와 `requirements.txt`이 포함된 원본 소스 폴더 `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`에서 빠른 시작을 실행합니다. 번역된 노트북을 여는 경우 공통 도우미를 가져오는 셀을 실행하기 전에 커널 작업 디렉터리를 같은 원본 폴더로 설정하세요.

독립 실행형 CLI 명령은 원본 레슨 디렉터리 [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/)에서 실행하세요.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Foundry Local 또는 Ollama에 대해서는 노트북의 첫 번째 셀을 참조하세요. 테스트 파일은 위의 소스에서 한 번 다운로드되어 `./data`에 캐시됩니다. 고정된 시드로 샘플을 추출하므로 모든 모델이 동일한 항목을 평가합니다.

## 결과

전체 실행: 연역 항목 200개 (깊이당 50개, 참/거짓 균형)와 가추 항목 200개 (Animal 100개, Person 100개)를 A100 한 개에서 vLLM로 제공했습니다.

* **Phi-4-mini-reasoning**: 모델 카드의 샘플링 설정 (temperature 0.8, top-p 0.95), `max_tokens` 12288, 3회 실행의 평균 ± 표준편차.
* **Phi-4-mini-instruct**: 동일한 프롬프트, 그리디 디코딩, `max_tokens` 4096, 1회 실행. 비추론 기준 모델로 포함했습니다.

| 구분 | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **가추 (전체)** | 200 | **88.2 ± 3.3** | 64.0 |
| 가추 / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| 가추 / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **연역 (전체)** | 200 | 74.0 ± 2.8 | **78.5** |
| 연역 / 깊이 2 | 50 | 82.0 ± 2.0 | 80.0 |
| 연역 / 깊이 3 | 50 | 78.0 ± 6.0 | 74.0 |
| 연역 / 깊이 4 | 50 | 66.0 ± 4.0 | 84.0 |
| 연역 / 깊이 5 | 50 | 70.0 ± 4.0 | 76.0 |
| 연역 / **부정이 있는** 규칙 | 93 | **56.3 ± 3.8** | 64.5 |
| 연역 / 부정이 없는 규칙 | 107 | 89.4 ± 1.9 | 90.7 |

표본이 작으므로 (깊이당 n = 50) 몇 점 차이는 잡음으로 취급하세요.

### 수치가 보여 주는 것

1. **가추에서는 추론 모델이 뚜렷한 도움이 됩니다** (+24점). 지시 수행 모델의 주요 실패는 잘못된 추측이 아닙니다. 200개 중 52개 사례에서 `None`라고 답하며 관찰이 이미 도출된다고 주장하고 작업의 전제를 거부합니다. Phi-4-mini-reasoning는 이런 응답을 거의 하지 않습니다.
2. **부정은 연역의 취약점입니다.** 부정이 없을 때 두 모델은 모두 90%에 가깝습니다. 폐쇄 세계 가정 (*도출할 수 없음*은 *거짓*을 뜻함)으로 읽어야 하는 `If someone is not big then they are poor`와 같은 규칙에서는 Phi-4-mini-reasoning가 우연 수준에 가까운 56%로 떨어집니다. 추론 과정에는 하나의 연쇄 안에서 폐쇄 세계와 개방 세계 해석을 혼합하는 모습이 나타납니다 ("고양이는 강력하지 않을 수도 있다").
3. **더 많은 사고는 경고 신호입니다.** 세 번의 실행에서 연역 항목의 *오답* 완성 길이 중앙값은 정답의 2.6×입니다 (3,912 대 1,516 토큰). 가추 항목에서는 4.2×입니다 (7,076 대 1,667). 토큰 예산은 비용이 적게 드는 신뢰도 신호입니다. 긴 추론 과정은 다시 살펴보거나 재시도할 가치가 있습니다.
4. **12k 토큰에서는 잘림이 드뭅니다** (실행당 400개 중 4-8개). 더 작은 `max_tokens` 예산에서는 실제 오류 원인이 되므로 모델을 탓하기 전에 `finish_reason`를 확인하세요. `max_tokens`에서 잘린 응답은 이미 최종 답변 줄을 작성한 경우에만 집계됩니다.
5. **방어적으로 구문 분석하세요.** 응답의 2-5%에서 Phi-4-mini-reasoning는 잘못된 형식의 태그 (예: `</roll`)로 추론을 닫은 후 정상적인 `Final answer:` 줄을 제공합니다. 파서는 올바른 형식의 `</think>`에 의존하지 않고 마지막 답변 줄을 읽으며 서버가 여는 `<think>` 태그를 반환하는지와 관계없이 작동합니다.

## 오류 유형

`reasoning_eval.py`는 모든 오답에 레이블을 지정하므로 400개의 추론 과정을 읽는 대신 실패 유형을 집계할 수 있습니다.

| 작업 | 오류 유형 | 의미 |
|---|---|---|
| 연역 | `false_positive` / `false_negative` | 거짓 명제에 참으로 답하거나 참 명제에 거짓으로 답함 |
| 가추 | `wrong_attribute` | 올바른 개체, 잘못된 속성 |
| 가추 | `wrong_entity` | 다른 개체에 관한 사실 |
| 가추 | `restated_known_fact` | 문맥에 이미 있는 사실로 관찰을 ‘설명’함 |
| 가추 | `denied_missing_fact` | 관찰이 이미 도출된다고 주장하며 ‘None’으로 답함 |
| 둘 다 | `truncated` / `no_answer` | `max_tokens`에서 중단되었거나 구문 분석 가능한 최종 줄이 없음 |

## 샘플 수정

* **다른 모델**: `MODEL` (또는 `--model`)를 변경합니다. Phi-4-reasoning, Phi-4-reasoning-plus 및 미세 조정된 체크포인트는 OpenAI 호환 API를 통해 제공되는 한 작동합니다.
* **자체 데이터**: `Example` 객체 (`context`, `question`, `answer`)를 반환하는 로더를 작성합니다. 프롬프트, 파서 및 보고서는 그대로 유지됩니다.
* **더 큰 실행**: `per_depth` / `per_domain`를 늘립니다. 각 PARARULE-Plus 깊이에는 약 2,700개의 테스트 항목이 있고 각 AbductionRules 도메인에는 약 600개의 문맥이 있습니다.

## 제한 사항

* 합성 규칙 기반 데이터는 규칙 준수를 검사하며 세계 지식을 검사하지 않습니다. 점수를 일반적인 추론 능력으로 해석하지 마세요.
* 가추 채점은 정규화 후 정확히 일치하는지 확인합니다. *Simple* 분할에는 관찰당 유효한 설명이 하나이므로 공정하게 평가할 수 있지만 교란된 분할에는 예측된 사실이 실제로 관찰을 함의하는지 검증하는 검사기가 필요합니다.
* 위의 결과는 하나의 프롬프트 템플릿에서 얻었습니다. 프롬프트 표현, 특히 폐쇄 세계 가정의 설명 방식은 두 모델 모두에 영향을 줍니다.

## 참고 자료

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning 모델 카드](https://huggingface.co/microsoft/Phi-4-mini-reasoning) 및 [기술 보고서](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->