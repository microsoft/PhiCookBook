# Evaluando el razonamiento deductivo y abductivo con Phi-4-mini-reasoning

Antes de ejecutar los comandos de configuración, descarga [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) y [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) y guarda ambos en la misma carpeta que el cuaderno. Usa esa carpeta como directorio de trabajo del kernel del cuaderno.

Esta muestra mide qué tan bien maneja Phi-4-mini-reasoning el razonamiento **lógico**, a diferencia de las matemáticas, y muestra cómo descubrir *dónde* falla. Utiliza dos pequeños puntos de referencia abiertos construidos a partir de hechos y reglas sintéticas:

| Tarea | Pregunta | Conjunto de datos |
|---|---|---|
| **Deductivo** | Dados hechos y reglas, ¿una afirmación es Verdadera o Falsa? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), profundidad 2-5 (MIT) |
| **Abductivo** | Dados hechos, reglas y una observación que no se sigue, ¿qué único hecho faltante la explica? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

El código de evaluación se comunica con cualquier **endpoint compatible con OpenAI**, por lo que se ejecuta sin cambios contra [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM o una implementación de Microsoft Foundry.

## Archivos

| Archivo | Qué hace |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Guía paso a paso: elige un endpoint, carga datos, ejecuta, lee el desglose de precisión y errores (80 ítems, unos minutos en una GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Carga de datos, prompts, análisis de respuestas, puntuación y clasificación de errores. También una herramienta de línea de comandos para ejecuciones más grandes |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Inicio rápido

Ejecuta el inicio rápido desde la carpeta `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` del repositorio. Allí están `reasoning_eval.py` y `requirements.txt`. Para ejecutar la evaluación desde esa carpeta, abre [el cuaderno original](./phi4_logical_reasoning_eval.ipynb). Si abres el cuaderno traducido, configura el directorio de trabajo del kernel en esa misma carpeta antes de ejecutar las celdas.

Ejecuta los comandos independientes de la CLI desde el directorio original de la lección [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Para Foundry Local u Ollama, consulte la primera celda del cuaderno. Los archivos de prueba se descargan una vez desde las fuentes anteriores y se almacenan en caché en `./data`. Las muestras se extraen con una semilla fija, por lo que cada modelo ve los mismos ítems.

## Resultados

Ejecución completa: 200 ítems deductivos (50 por profundidad, equilibrados Verdadero/Falso) y 200 ítems abductivos (100 Animal, 100 Persona), atendidos con vLLM en una A100.

* **Phi-4-mini-reasoning**: configuraciones de muestreo de la tarjeta del modelo (temperatura 0.8, top-p 0.95), `max_tokens` 12288, media ± std sobre 3 ejecuciones.
* **Phi-4-mini-instruct**: mismos avisos, decodificación codiciosa, `max_tokens` 4096, 1 ejecución, incluido como línea base sin razonamiento.

| Slice | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abductive (all)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abductive / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abductive / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Deductive (all)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deductive / depth 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deductive / depth 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deductive / depth 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deductive / depth 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deducción / reglas **con negación** | 93 | **56.3 ± 3.8** | 64.5 |
| Deducción / reglas sin negación | 107 | 89.4 ± 1.9 | 90.7 |

Estas son muestras pequeñas (n = 50 por profundidad), así que trate las diferencias de unos pocos puntos como ruido.

### Lo que muestran los números

1. **La abducción es donde el modelo de razonamiento claramente ayuda** (+24 puntos). El principal fallo del modelo instruct es no ser una suposición errónea. En 52 de 200 casos responde `None`, insistiendo que la observación ya se desprende y rechazando la premisa de la tarea. Phi-4-mini-reasoning casi nunca hace esto.
2. **La negación es el punto débil para la deducción.** Sin negación, ambos modelos están cerca del 90%. Con reglas como `If someone is not big then they are poor`, que deben leerse bajo la suposición de mundo cerrado (*no derivable* significa *falso*), Phi-4-mini-reasoning baja al 56%, cerca del azar. Los rastros muestran que mezcla lectura de mundo cerrado y abierto ("el gato podría no ser poderoso") dentro de una misma cadena.
3. **Pensar más es una señal de advertencia.** A lo largo de las tres ejecuciones, la longitud mediana de la finalización de respuestas *incorrectas* es 2.6× la de las correctas en ítems deductivos (3,912 vs 1,516 tokens) y 4.2× en ítems abductivos (7,076 vs 1,667). Un presupuesto de tokens es una señal barata de confianza: los rastros largos merecen una segunda mirada o un reintento.
4. **La truncación es rara a 12k tokens** (4-8 de 400 por ejecución). Con un presupuesto `max_tokens` menor, se vuelve una fuente real de errores, así que revise `finish_reason` antes de culpar al modelo. Una respuesta cortada en `max_tokens` solo cuenta si ya había escrito su línea final de respuesta.
5. **Analice defensivamente.** En el 2-5% de las respuestas, Phi-4-mini-reasoning cierra su razonamiento con una etiqueta mal formada (por ejemplo `</roll`) y luego da una línea `Final answer:` normal. Los analizadores leen la última línea de respuesta en lugar de confiar en un `</think>` bien formado, y funcionan tanto si el servidor retorna la etiqueta apertura `<think>` como si no.

## Tipos de error

`reasoning_eval.py` etiqueta cada respuesta errónea, así que puede contar modos de fallo en lugar de leer 400 rastros:

| Tarea | Tipo de error | Significado |
|---|---|---|
| deductiva | `false_positive` / `false_negative` | respondió Verdadero a una afirmación Falsa / Falso a una Verdadera |
| abductiva | `wrong_attribute` | entidad correcta, propiedad equivocada |
| abductiva | `wrong_entity` | un hecho sobre una entidad diferente |
| abductiva | `restated_known_fact` | "explicó" la observación con un hecho ya en el contexto |
| abductiva | `denied_missing_fact` | respondió "Ninguno", afirmando que la observación ya se desprende |
| ambos | `truncated` / `no_answer` | se detuvo en `max_tokens`, o sin línea final parseable |

## Adaptando la muestra

* **Otro modelo**: cambiar `MODEL` (o `--model`). Los puntos de control Phi-4-reasoning, Phi-4-reasoning-plus y fine-tuned funcionan siempre que se sirvan detrás de una API compatible con OpenAI.
* **Tus propios datos**: escribe un cargador que devuelva objetos `Example` (`context`, `question`, `answer`). Los prompts, analizadores e informes permanecen iguales.
* **Ejecuciones más grandes**: aumenta `per_depth` / `per_domain`. Cada profundidad de PARARULE-Plus tiene alrededor de 2,700 ítems de prueba y cada dominio de AbductionRules unos 600 contextos.

## Limitaciones

* Los datos sintéticos basados en reglas verifican el seguimiento de reglas, no el conocimiento del mundo. No interpretes las puntuaciones como una habilidad general de razonamiento.
* La puntuación abductiva es una coincidencia exacta después de la normalización. La división *Simple* tiene una única explicación válida por observación, lo que mantiene esto justo, pero las divisiones confusas requerirían un verificador que confirme si un hecho predicho realmente implica la observación.
* Los resultados anteriores provienen de una sola plantilla de prompt. La redacción del prompt afecta a ambos modelos, especialmente en cómo se explica la suposición de mundo cerrado.

## Referencias

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock y Jiamou Liu. 2022. *Razonamiento Deductivo en Múltiples Pasos sobre Lenguaje Natural: Un Estudio Empírico sobre Generalización Fuera de Distribución.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann y Michael Witbrock. 2022. *AbductionRules: Entrenando Transformers para Explicar Entradas Inesperadas.* Findings of ACL 2022.
* [Ficha técnica del modelo Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) y [informe técnico](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->