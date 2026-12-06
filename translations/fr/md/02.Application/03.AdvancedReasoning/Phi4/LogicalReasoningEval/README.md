# Évaluation du raisonnement déductif et abductif avec Phi-4-mini-reasoning

Avant d’exécuter les commandes de configuration, téléchargez [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) et [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) et enregistrez les deux fichiers dans le même dossier que le notebook. Utilisez ce dossier comme répertoire de travail du noyau du notebook.

Cet exemple mesure la capacité de Phi-4-mini-reasoning à gérer le raisonnement **logique**, par opposition aux mathématiques, et montre comment identifier *où* il échoue. Il utilise deux petits benchmarks ouverts construits à partir de faits et règles synthétiques :

| Tâche | Question | Jeu de données |
|---|---|---|
| **Déductif** | Étant donnés des faits et des règles, une affirmation est-elle vraie ou fausse ? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), profondeur 2-5 (MIT) |
| **Abductif** | Étant donné des faits, des règles et une observation qui ne suit pas, quel fait manquant unique l’explique ? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

Le code d’évaluation communique avec n’importe quel **point de terminaison compatible OpenAI**, il s’exécute donc sans modification avec [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM ou un déploiement Microsoft Foundry.

## Fichiers

| Fichier | Fonction |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Guide pas à pas : choisir un point de terminaison, charger les données, exécuter, lire la répartition des précisions et erreurs (80 items, quelques minutes sur un GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Chargement des données, prompts, analyse des réponses, calcul des scores et classification des erreurs. Aussi un outil en ligne de commande pour des exécutions plus volumineuses |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Démarrage rapide

Suivez le démarrage rapide depuis le dossier `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` du dépôt, qui contient `reasoning_eval.py` et `requirements.txt`. Pour lancer l’évaluation depuis ce dossier, ouvrez [le notebook source](./phi4_logical_reasoning_eval.ipynb). Si vous ouvrez le notebook traduit, définissez ce même dossier comme répertoire de travail du noyau avant d’exécuter les cellules.

Exécutez les commandes CLI autonomes depuis le répertoire d’origine de la leçon [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Pour Foundry Local ou Ollama, voir la première cellule du notebook. Les fichiers de test sont téléchargés une seule fois depuis les sources ci-dessus et mis en cache dans `./data`. Les échantillons sont tirés avec une graine fixe, donc chaque modèle voit les mêmes items.

## Résultats

Exécution complète : 200 items déductifs (50 par profondeur, équilibrés Vrai/Faux) et 200 items abductifs (100 Animal, 100 Personne), servis avec vLLM sur un A100.

* **Phi-4-mini-reasoning** : paramètres d’échantillonnage de la fiche modèle (température 0.8, top-p 0.95), `max_tokens` 12288, moyenne ± écart type sur 3 exécutions.
* **Phi-4-mini-instruct** : mêmes prompts, décodage glouton, `max_tokens` 4096, 1 exécution, inclus comme baseline non raisonnée.

| Tranche | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abductif (total)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abductif / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abductif / Personne | 100 | 89.0 ± 1.7 | 62.0 |
| **Déductif (total)** | 200 | 74.0 ± 2.8 | **78.5** |
| Déductif / profondeur 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Déductif / profondeur 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Déductif / profondeur 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Déductif / profondeur 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Déductif / règles **avec négation** | 93 | **56.3 ± 3.8** | 64.5 |
| Déductif / règles sans négation | 107 | 89.4 ± 1.9 | 90.7 |

Ce sont de petits échantillons (n = 50 par profondeur), donc considérez les différences de quelques points comme du bruit.

### Ce que montrent les chiffres

1. **L’abduction est là où le modèle de raisonnement aide clairement** (+24 points). L’échec principal du modèle instructif n’est pas une mauvaise supposition. Dans 52 cas sur 200, il répond `None`, insistant que l’observation suit déjà et refusant la prémisse de la tâche. Phi-4-mini-reasoning le fait presque jamais.
2. **La négation est le point faible de la déduction.** Sans négation, les deux modèles atteignent près de 90 %. Avec des règles comme `If someone is not big then they are poor`, qui doivent être lues sous l’hypothèse du monde clos (*non dérivable* signifie *faux*), Phi-4-mini-reasoning tombe à 56 %, proche du hasard. Les traces montrent un mélange de lecture du monde fermé et ouvert ("le chat pourrait ne pas être puissant") dans une même chaîne.
3. **Penser davantage est un signe d’alerte.** Sur les trois exécutions, la longueur médiane des complétions pour les réponses *fausses* est 2,6× celle des bonnes sur les items déductifs (3 912 contre 1 516 tokens) et 4,2× sur les items abductifs (7 076 contre 1 667). Un budget de tokens est un signal de confiance peu coûteux : les longues traces méritent un second examen ou une nouvelle tentative.
4. **La troncature est rare à 12k tokens** (4-8 sur 400 par exécution). Avec un budget `max_tokens` plus petit, elle devient une vraie source d’erreurs, donc vérifiez `finish_reason` avant de blâmer le modèle. Une réponse coupée à `max_tokens` ne compte que si elle avait déjà écrit sa ligne finale de réponse.
5. **Parser à la défensive.** Dans 2 à 5 % des réponses, Phi-4-mini-reasoning ferme son raisonnement avec une balise malformée (par exemple `</roll`) puis donne une ligne `Final answer:` normale. Les parseurs lisent la dernière ligne de réponse plutôt que de se fier à une `</think>` bien formée, et ils fonctionnent que le serveur retourne ou non la balise d’ouverture `<think>`.

## Types d’erreurs

`reasoning_eval.py` étiquette chaque mauvaise réponse, vous pouvez donc compter les modes d’échec plutôt que lire 400 traces :

| Tâche | Type d’erreur | Signification |
|---|---|---|
| déductif | `false_positive` / `false_negative` | a répondu Vrai pour une affirmation Fausse / Faux pour une affirmation Vraie |
| abductif | `wrong_attribute` | bonne entité, mauvaise propriété |
| abductif | `wrong_entity` | un fait concernant une entité différente |
| abductif | `restated_known_fact` | a "expliqué" l’observation avec un fait déjà dans le contexte |
| abductif | `denied_missing_fact` | a répondu "None", prétendant que l’observation suit déjà |
| les deux | `truncated` / `no_answer` | arrêt à `max_tokens`, ou absence de ligne finale analysable |

## Adapter l’échantillon

* **Un autre modèle** : changez `MODEL` (ou `--model`). Phi-4-reasoning, Phi-4-reasoning-plus et les checkpoints affinés fonctionnent tant qu’ils sont servis derrière une API compatible OpenAI.
* **Vos propres données** : écrivez un chargeur qui retourne des objets `Example` (`context`, `question`, `answer`). Les prompts, parsers et rapports restent identiques.
* **Exécutions plus grandes** : augmentez `per_depth` / `per_domain`. Chaque profondeur PARARULE-Plus a environ 2 700 items de test et chaque domaine AbductionRules environ 600 contextes.

## Limitations

* Les données synthétiques basées sur des règles vérifient le suivi des règles, pas la connaissance du monde. Ne lisez pas les scores comme une capacité de raisonnement générale.
* Le score abductif est une correspondance exacte après normalisation. Le *Simple* split a une explication valide unique par observation, ce qui reste équitable, mais les splits confondus nécessiteraient un vérificateur qui confirme si un fait prédit implique effectivement l’observation.
* Les résultats ci-dessus proviennent d’un seul template de prompt. La formulation du prompt affecte les deux modèles, notamment la façon dont l’hypothèse du monde clos est expliquée.

## Références

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock et Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann et Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Fiche modèle Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) et [rapport technique](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->