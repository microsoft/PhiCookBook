# Avaliando raciocínios dedutivos e abdutivos com Phi-4-mini-reasoning

Antes de executar os comandos de configuração, baixe [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) e [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) e salve ambos na mesma pasta do notebook. Use essa pasta como diretório de trabalho do kernel do notebook.

Esta amostra mede quão bem o Phi-4-mini-reasoning lida com raciocínio **lógico**, em oposição à matemática, e mostra como descobrir *onde* ele falha. Ela usa dois pequenos benchmarks abertos construídos a partir de fatos e regras sintéticas:

| Tarefa | Questão | Conjunto de dados |
|---|---|---|
| **Dedutivo** | Dado fatos e regras, uma afirmação é Verdadeira ou Falsa? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), profundidade 2-5 (MIT) |
| **Abdutivo** | Dado fatos, regras e uma observação que não se segue, qual único fato ausente a explica? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), divisão *Simples* (MIT) |

O código de avaliação se comunica com qualquer **endpoint compatível com OpenAI**, então é executado sem alterações contra [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM ou uma implantação Microsoft Foundry.

## Arquivos

| Arquivo | O que faz |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Passo a passo: escolha um endpoint, carregue dados, execute, leia a precisão detalhada e erros (itens 80, poucos minutos em uma GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Carregamento dos dados, prompts, análise das respostas, pontuação e classificação de erros. Também uma ferramenta de linha de comando para execuções maiores |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Início rápido

Execute o início rápido a partir da pasta fonte canônica `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, que contém `reasoning_eval.py` e `requirements.txt`. Se você abrir o notebook localizado, defina seu diretório de trabalho do kernel para a mesma pasta canônica antes de executar as células que importam o assistente compartilhado.

Execute os comandos independentes da CLI no diretório original da lição [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Para Foundry Local ou Ollama, veja a primeira célula do notebook. Os arquivos de teste são baixados uma vez das fontes acima e armazenados em cache em `./data`. As amostras são sorteadas com uma semente fixa, então todo modelo vê os mesmos itens.

## Resultados

Execução completa: itens dedutivos do 200 (50 por profundidade, equilibrados Verdadeiro/Falso) e itens abdutivos do 200 (100 Animal, 100 Pessoa), servidos com vLLM em um A100.

* **Phi-4-mini-reasoning**: configurações de amostragem do cartão do modelo (temperatura 0.8, top-p 0.95), `max_tokens` 12288, média ± desvio padrão de 3 execuções.
* **Phi-4-mini-instruct**: mesmos prompts, decodificação gananciosa, `max_tokens` 4096, execução 1, incluído como referência sem raciocínio.

| Fatia | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abdutivo (todos)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abdutivo / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abdutivo / Pessoa | 100 | 89.0 ± 1.7 | 62.0 |
| **Dedutivo (todos)** | 200 | 74.0 ± 2.8 | **78.5** |
| Dedutivo / profundidade 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Dedutivo / profundidade 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Dedutivo / profundidade 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Dedutivo / profundidade 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Dedutivo / regras **com negação** | 93 | **56.3 ± 3.8** | 64.5 |
| Dedutivo / regras sem negação | 107 | 89.4 ± 1.9 | 90.7 |

Estas são pequenas amostras (n = 50 por profundidade), então considere diferenças de poucos pontos como ruído.

### O que os números mostram

1. **O modelo de raciocínio oferece uma vantagem clara nas tarefas de abdução** (+24 pontos). A principal falha do modelo instruído não é um palpite errado. Em 52 de 200 casos, ele responde `None`, insistindo que a observação já se segue e recusando a premissa da tarefa. O Phi-4-mini-reasoning quase nunca faz isso.
2. **A negação é o ponto fraco da dedução.** Sem negação, ambos modelos ficam perto de 90%. Com regras como `If someone is not big then they are poor`, que devem ser lidas sob a suposição de mundo fechado (*não derivável* significa *falso*), o Phi-4-mini-reasoning desce para 56%, próximo do acaso. Os rastros mostram que ele mistura leituras de mundo fechado e aberto ("o gato pode não ser poderoso") numa única cadeia.
3. **Mais raciocínio é um sinal de alerta.** Nas três execuções, o comprimento mediano das respostas *erradas* é 2.6× do das corretas nos itens dedutivos (3,912 vs 1,516 tokens) e 4.2× nos abdutivos (7,076 vs 1,667). Um orçamento de tokens é um sinal barato de confiança: rastros longos merecem uma segunda olhada ou uma nova tentativa.
4. **Truncamento é raro com 12k tokens** (4-8 de 400 por execução). Com um orçamento menor `max_tokens`, torna-se uma fonte real de erros, então verifique `finish_reason` antes de culpar o modelo. Uma resposta cortada em `max_tokens` só conta se já estivesse com a linha final da resposta escrita.
5. **Analise defensivamente.** Em 2-5% das respostas, Phi-4-mini-reasoning encerra seu raciocínio com uma tag malformada (exemplo: `</roll`) e depois dá uma linha normal `Final answer:`. Os analisadores leem a última linha da resposta em vez de confiar numa `</think>` bem formada, e funcionam mesmo que o servidor não retorne a tag de abertura `<think>`.

## Tipos de erro

O `reasoning_eval.py` rotula cada resposta errada, para você contar modos de falha em vez de ler 400 rastros:

| Tarefa | Tipo de erro | Significado |
|---|---|---|
| dedutivo | `false_positive` / `false_negative` | respondeu Verdadeiro para uma afirmação Falsa / Falso para uma Verdadeira |
| abdutivo | `wrong_attribute` | entidade certa, propriedade errada |
| abdutivo | `wrong_entity` | um fato sobre uma entidade diferente |
| abdutivo | `restated_known_fact` | "explicou" a observação com um fato já no contexto |
| abdutivo | `denied_missing_fact` | respondeu "Nenhum", alegando que a observação já se segue |
| ambos | `truncated` / `no_answer` | parou no `max_tokens` ou sem linha final analisável |

## Adaptando a amostra

* **Outro modelo**: altere `MODEL` (ou `--model`). Phi-4-reasoning, Phi-4-reasoning-plus e checkpoints afinados funcionam desde que sejam servidos por uma API compatível com OpenAI.
* **Seus próprios dados**: escreva um carregador que retorne objetos `Example` (`context`, `question`, `answer`). Os prompts, analisadores e relatórios permanecem os mesmos.
* **Execuções maiores**: aumente `per_depth` / `per_domain`. Cada profundidade PARARULE-Plus tem cerca de 2,700 itens de teste e cada domínio AbductionRules cerca de 600 contextos.

## Limitações

* Dados sintéticos baseados em regras testam o seguimento das regras, não o conhecimento do mundo. Não interprete as pontuações como habilidade geral de raciocínio.
* A pontuação abdutiva é correspondência exata após normalização. A divisão *Simples* tem uma única explicação válida por observação, o que mantém justiça, mas as divisões com múltiplas causas precisariam de um verificador que confirme se um fato previsto realmente implica a observação.
* Os resultados acima vêm de um template de prompt. A formulação do prompt afeta ambos os modelos, especialmente como a suposição de mundo fechado é explicada.

## Referências

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [card do modelo Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) e [relatório técnico](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->