## Μοντέλα GitHub (αποσυρμένα) - Gamma γρήγορη εκκίνηση με το OpenAI SDK

> [!IMPORTANT]
> **Τα Μοντέλα GitHub αποσύρθηκαν στις 30 Ιουλίου 2026** ([Ημερολόγιο αλλαγών GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Το playground, ο κατάλογος μοντέλων και το inference API δεν είναι πλέον διαθέσιμα, επομένως τα παλιά `https://models.inference.ai.azure.com` και `https://models.github.ai/inference` endpoints δεν λειτουργούν πλέον. Το beta SDK Azure AI Inference (`azure-ai-inference`) που χρησιμοποιούσαν παλαιότερες εκδόσεις αυτής της σελίδας επίσης [αποσύρθηκε στις 26 Αυγούστου 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Τα παραδείγματα παρακάτω τώρα χρησιμοποιούν το [OpenAI SDK](https://github.com/openai/openai-python) με ένα endpoint συμβατό με OpenAI. Μπορείτε να χρησιμοποιήσετε είτε:
> - **Microsoft Foundry** (cloud, απαιτεί συνδρομή Azure): αναπτύξτε ένα μοντέλο Phi και χρησιμοποιήστε `https://<resource>.openai.azure.com/openai/v1/`. Δείτε [Ξεκινώντας με το Microsoft Foundry](./AzureAIFoundry_QuickStart.md) και [Μετακίνηση από το Azure AI Inference SDK στο OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (τρέχει στη δική σας συσκευή, δεν απαιτείται συνδρομή Azure): δείτε [Phi στο Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Ρύθμιση

Τα παραδείγματα διαβάζουν τρεις μεταβλητές περιβάλλοντος:

| Μεταβλητή | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (λάβετε τη θύρα από `foundry server status`) |
| `OPENAI_API_KEY` | Το κλειδί API του Foundry resource σας | Οποιαδήποτε μη κενή τιμή, για παράδειγμα `none` |
| `MODEL` | Το όνομα της ανάπτυξής σας, για παράδειγμα μια ανάπτυξη του `Phi-4-mini-instruct` | Το αναγνωριστικό μοντέλου που εμφανίζει το `foundry model list --loaded --verbose`, αφού ξεκινήσετε ένα μοντέλο όπως το `foundry run phi-4-mini` |

Αν χρησιμοποιείτε bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Αν χρησιμοποιείτε powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Αν χρησιμοποιείτε το Windows command prompt:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Για να χρησιμοποιήσετε το Microsoft Entra ID αντί για κλειδί API με το Microsoft Foundry, δείτε τον [οδηγό μετανάστευσης](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Παράδειγμα Python

### Εγκατάσταση εξαρτήσεων
Εγκαταστήστε το OpenAI SDK χρησιμοποιώντας pip:

```
pip install openai
```
### Εκτέλεση βασικού παραδείγματος κώδικα

Αυτό το παράδειγμα δείχνει μια βασική κλήση στο API ολοκλήρωσης συνομιλίας. Η κλήση είναι συγχρονισμένη.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    model=os.environ["MODEL"],
    temperature=1.,
    max_tokens=1000,
    top_p=1.
)

print(response.choices[0].message.content)
```

### Εκτέλεση συνομιλίας πολλαπλών γύρων

Αυτό το παράδειγμα δείχνει συνομιλία πολλαπλών γύρων με το API ολοκλήρωσης συνομιλίας. Όταν χρησιμοποιείτε το μοντέλο για μια εφαρμογή συνομιλίας, θα πρέπει να διαχειριστείτε το ιστορικό αυτής της συνομιλίας και να στέλνετε τα τελευταία μηνύματα στο μοντέλο.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]

response = client.chat.completions.create(messages=messages, model=os.environ["MODEL"])

print(response.choices[0].message.content)
```

### Ροή εξόδου

Για καλύτερη εμπειρία χρήστη, θα θέλετε να κάνετε ροή της απόκρισης του μοντέλου ώστε ο πρώτος τόκος να εμφανίζεται νωρίς και να αποφεύγετε την αναμονή για μεγάλες αποκρίσεις.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    stream=True,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Give me 5 good reasons why I should exercise every day."},
    ],
    model=os.environ["MODEL"],
)

for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")

client.close()
```
## JavaScript 

### Εγκατάσταση εξαρτήσεων

Εγκαταστήστε το Node.js, έπειτα ανοίξτε ένα τερματικό στον φάκελό σας και τρέξτε:

```
npm install openai
```

Για κάθε απόσπασμα κώδικα παρακάτω, αντιγράψτε το περιεχόμενο σε αρχείο sample.mjs και τρέξτε με node sample.mjs.

### Εκτέλεση βασικού παραδείγματος κώδικα

Αυτό το παράδειγμα δείχνει μια βασική κλήση στο API ολοκλήρωσης συνομιλίας.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" }
  ],
  model: process.env["MODEL"],
  temperature: 1.,
  max_tokens: 1000,
  top_p: 1.
});

console.log(response.choices[0].message.content);
```

### Εκτέλεση συνομιλίας πολλαπλών γύρων

Αυτό το παράδειγμα δείχνει συνομιλία πολλαπλών γύρων με το API ολοκλήρωσης συνομιλίας. Όταν χρησιμοποιείτε το μοντέλο για μια εφαρμογή συνομιλίας, θα πρέπει να διαχειριστείτε το ιστορικό αυτής της συνομιλίας και να στέλνετε τα τελευταία μηνύματα στο μοντέλο.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" },
    { role: "assistant", content: "The capital of France is Paris." },
    { role: "user", content: "What about Spain?" },
  ],
  model: process.env["MODEL"],
});

for (const choice of response.choices) {
  console.log(choice.message.content);
}
```

### Ροή εξόδου
Για καλύτερη εμπειρία χρήστη, θα θέλετε να κάνετε ροή της απόκρισης του μοντέλου ώστε ο πρώτος τόκος να εμφανίζεται νωρίς και να αποφεύγετε την αναμονή για μεγάλες αποκρίσεις.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const stream = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Give me 5 good reasons why I should exercise every day." },
  ],
  model: process.env["MODEL"],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
```

## REST 

### Εκτέλεση βασικού παραδείγματος κώδικα

Επικολλήστε τα παρακάτω σε ένα bash shell. Το Microsoft Foundry διαβάζει το κλειδί από την κεφαλίδα `api-key`· το Foundry Local το αγνοεί.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Εκτέλεση συνομιλίας πολλαπλών γύρων

Καλέστε το API ολοκλήρωσης συνομιλίας και περάστε το ιστορικό συνομιλίας:

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            },
            {
                "role": "assistant",
                "content": "The capital of France is Paris."
            },
            {
                "role": "user",
                "content": "What about Spain?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Ροή εξόδου

Αυτό είναι ένα παράδειγμα κλήσης του endpoint και ροής της απόκρισης.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Give me 5 good reasons why I should exercise every day."
            }
        ],
        "stream": true,
        "model": "'"$MODEL"'"
    }'
```

### Γνωστοποιήσεις

Θυμηθείτε ότι όταν αλληλεπιδράτε με ένα μοντέλο πειραματίζεστε με τεχνητή νοημοσύνη, επομένως είναι πιθανές οι λάθος απαντήσεις περιεχομένου.

Αν χρησιμοποιείτε Microsoft Foundry, ρυθμίστε τα φίλτρα περιεχομένου της ανάπτυξής σας ώστε να καλύπτουν τις απαιτήσεις σας.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->