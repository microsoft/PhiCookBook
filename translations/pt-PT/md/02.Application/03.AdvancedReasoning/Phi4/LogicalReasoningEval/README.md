# Avaliação do raciocínio dedutivo e abdutivo com Phi-4-mini-reasoning

Antes de executar os comandos de configuração, transfira [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) e [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) e guarde ambos na mesma pasta do bloco de notas. Utilize essa pasta como diretório de trabalho do kernel do bloco de notas.

Este exemplo avalia a eficácia do Phi-4-mini-reasoning no raciocínio **lógico**, em oposição à matemática, e mostra como identificar *onde* falha. Utiliza dois pequenos benchmarks abertos construídos a partir de factos e regras sintéticas:

| Tarefa | Pergunta | Conjunto de dados |
|---|---|---|
| **Dedutivo** | Dado factos e regras, é uma afirmação Verdadeira ou Falsa? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), profundidade 2-5 (MIT) |
| **Abdutivo** | Dado factos, regras e uma observação que não se segue, qual o único facto em falta que a explica? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), divisão *Simples* (MIT) |

O código de avaliação comunica com qualquer **endpoint compatível com OpenAI**, por isso executa inalterado contra [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM ou um deployment Microsoft Foundry.

## Ficheiros

| Ficheiro | O que faz |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Orientação passo a passo: escolher um endpoint, carregar dados, executar, ler a análise de precisão e erros (itens 80, alguns minutos numa GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Carregamento de dados, prompts, parsing de respostas, pontuação e classificação de erros. Também uma ferramenta de linha de comandos para execuções maiores |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Início rápido

Execute o início rápido a partir da pasta fonte canónica `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, que contém `reasoning_eval.py` e `requirements.txt`. Se abrir o notebook localizado, defina o diretório de trabalho do kernel para a mesma pasta canónica antes de executar as células que importam o ajudante partilhado.

Execute os comandos autónomos da CLI a partir do diretório original da lição [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Para Foundry Local ou Ollama, veja a primeira célula do notebook. Os ficheiros de teste são descarregados uma vez das fontes acima e cacheados em `./data`. As amostras são retiradas com uma semente fixa, para que cada modelo veja os mesmos itens.

## Resultados

Execução completa: itens dedutivos 200 (50 por profundidade, equilibrado Verdadeiro/Falso) e itens abdutivos 200 (100 Animal, 100 Pessoa), servidos com vLLM numa só A100.

* **Phi-4-mini-reasoning**: parâmetros de amostragem do cartão de modelo (temperatura 0.8, top-p 0.95), `max_tokens` 12288, média ± desvio padrão em 3 execuções.
* **Phi-4-mini-instruct**: mesmos prompts, decodificação gananciosa, `max_tokens` 4096, execução 1, incluído como baseline sem raciocínio.

| Fatia | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abdutivo (total)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abdutivo / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abdutivo / Pessoa | 100 | 89.0 ± 1.7 | 62.0 |
| **Dedutivo (total)** | 200 | 74.0 ± 2.8 | **78.5** |
| Dedutivo / profundidade 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Dedutivo / profundidade 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Dedutivo / profundidade 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Dedutivo / profundidade 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Dedutivo / regras **com negação** | 93 | **56.3 ± 3.8** | 64.5 |
| Dedutivo / regras sem negação | 107 | 89.4 ± 1.9 | 90.7 |

Estas são amostras pequenas (n = 50 por profundidade), por isso trate diferenças de alguns pontos como ruído.

### O que os números mostram

1. **Abdução é onde o modelo de raciocínio ajuda claramente** (+24 pontos). A principal falha do modelo instruct não é um palpite errado. Em 52 de 200 casos responde `None`, insistindo que a observação já se segue e recusando o pressuposto da tarefa. Phi-4-mini-reasoning quase nunca faz isto.
2. **Negação é o ponto fraco da dedução.** Sem negação, ambos os modelos estão perto de 90%. Com regras como `If someone is not big then they are poor`, que devem ser lidas sob a suposição de mundo fechado (*não derivável* significa *falso*), Phi-4-mini-reasoning cai para 56%, perto do acaso. Os registos mostram mistura de leitura de mundo fechado e aberto ("o gato pode não ser poderoso") dentro de uma cadeia.
3. **Mais reflexão é sinal de alerta.** Nas três execuções, o comprimento mediano das respostas *erradas* é 2.6× do das corretas em itens dedutivos (3,912 vs 1,516 tokens) e 4.2× em abdutivos (7,076 vs 1,667). Um orçamento de tokens é um sinal barato de confiança: traços longos merecem uma segunda análise ou nova tentativa.
4. **Truncamento é raro em 12k tokens** (4-8 de 400 por execução). Com um orçamento menor `max_tokens` torna-se uma fonte real de erros, por isso verifique `finish_reason` antes de culpar o modelo. Uma resposta cortada em `max_tokens` só conta se já tivesse escrito a linha final de resposta.
5. **Faça parsing defensivamente.** Em 2-5% das respostas, Phi-4-mini-reasoning termina o raciocínio com uma etiqueta malformada (por exemplo `</roll`) e depois dá uma linha `Final answer:` normal. Os parsers leem a última linha de resposta em vez de depender numa `</think>` bem formada; funciona mesmo que o servidor não devolva a etiqueta abridora `<think>`.

## Tipos de erro

`reasoning_eval.py` rotula cada resposta errada, por isso pode contar os modos de falha em vez de ler 400 registos:

| Tarefa | Tipo de erro | Significado |
|---|---|---|
| dedutivo | `false_positive` / `false_negative` | respondeu Verdadeiro para uma afirmação Falsa / Falso para uma Verdadeira |
| abdutivo | `wrong_attribute` | entidade correta, propriedade errada |
| abdutivo | `wrong_entity` | um facto sobre uma entidade diferente |
| abdutivo | `restated_known_fact` | "explicou" a observação com um facto já no contexto |
| abdutivo | `denied_missing_fact` | respondeu "Nenhumas", alegando que a observação já se segue |
| ambos | `truncated` / `no_answer` | parou em `max_tokens`, ou sem linha final parseável |

## Adaptação do exemplo

* **Outro modelo**: altere `MODEL` (ou `--model`). Phi-4-reasoning, Phi-4-reasoning-plus e checkpoints ajustados servem desde que estejam atrás de uma API compatível com OpenAI.
* **Os seus próprios dados**: escreva um carregador que retorne objetos `Example` (`context`, `question`, `answer`). Os prompts, parsers e relatórios mantêm-se iguais.
* **Execuções maiores**: aumente `per_depth` / `per_domain`. Cada profundidade PARARULE-Plus tem cerca de 2,700 itens de teste e cada domínio AbductionRules cerca de 600 contextos.

## Limitações

* Os dados sintéticos baseados em regras verificam o seguimento das regras, não o conhecimento do mundo. Não interprete as pontuações como a habilidade geral de raciocínio.
* A pontuação abdutiva é uma correspondência exata após normalização. A divisão *Simples* tem uma única explicação válida por observação, o que mantém a justiça, mas as divisões confundidas precisariam de um verificador para confirmar se um facto previsto de facto implica a observação.
* Os resultados acima vêm de um único template de prompt. A redação do prompt afeta ambos os modelos, especialmente como a suposição de mundo fechado é explicada.

## Referências

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [cartão do modelo Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) e [relatório técnico](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->