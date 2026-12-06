# Γρήγορη εκκίνηση με το Phi, το Microsoft Foundry και το OpenAI SDK

Υποβάλετε βασικά αιτήματα συνομιλίας, αιτήματα πολλών γύρων και αιτήματα με ροή αποκρίσεων μέσω του Microsoft Foundry Models ή χρησιμοποιήστε το Microsoft Foundry Local στη συσκευή σας.

Αυτά τα παραδείγματα χρησιμοποιούσαν προηγουμένως το GitHub Models, το οποίο αποσύρθηκε τον Ιούλιο του 2026.

## Ρύθμιση του παρόχου

Ολοκληρώστε πρώτα την [κοινή ρύθμιση Foundry](../../code/README-foundry.md). Καλύπτει τα προαπαιτούμενα συνδρομής Azure και έργου, τις αναπτύξεις, το RBAC **Cognitive Services OpenAI User**, το `az login`, την τοπική εγκατάσταση και το υλικό. Ορίστε τα `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` και τις μεταβλητές ανάπτυξης στο περιβάλλον της διεργασίας πριν ξεκινήσετε τα παραδείγματα.

Χρησιμοποιήστε το endpoint πόρου `/openai/v1/` για συμπερασμό στο cloud. Αυτή η έκδοση API είναι μέρος του URL· μην προσθέσετε παράμετρο ερωτήματος `api-version` με ημερομηνία. Για τοπικό συμπερασμό, αντιγράψτε το δημόσιο endpoint `/v1/` και το πλήρες αναγνωριστικό του φορτωμένου μοντέλου από το CLI.

## Python

Από τον ριζικό φάκελο του αποθετηρίου, εγκαταστήστε τις εξαρτήσεις με καθορισμένες εκδόσεις και κάντε την κοινή βοηθητική λειτουργία διαθέσιμη για εισαγωγή:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Στο bash, χρησιμοποιήστε `export PYTHONPATH="$PWD/code"`. Αποθηκεύστε κάθε απόσπασμα ως `sample.py` και εκτελέστε το `python sample.py` από αυτό το τερματικό.

### Υποβολή βασικού αιτήματος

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

### Συνέχιση συνομιλίας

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

### Λήψη απόκρισης σε ροή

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

## JavaScript και TypeScript

Χρησιμοποιήστε το δοκιμασμένο [factory προγράμματος-πελάτη TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) για την ίδια επιλογή παρόχου και τον ίδιο έλεγχο ταυτότητας. Στον [φάκελο της επέκτασης](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), εκτελέστε:

```powershell
npm ci
npm run compile-tests
```

Αποθηκεύστε αυτό το παράδειγμα JavaScript ως `sample.cjs` σε αυτόν τον φάκελο και εκτελέστε το `node sample.cjs` από το τερματικό όπου διαμορφώσατε τις μεταβλητές περιβάλλοντος:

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

Το factory χρησιμοποιεί τα πακέτα `openai` και `@azure/identity` με καθορισμένες εκδόσεις. Δεν φορτώνει αυτόματα το `.env` εκτός του προγράμματος εντοπισμού σφαλμάτων του VS Code. Δείτε το [README της επέκτασης](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) για να εκτελέσετε τον πλήρη συμμετέχοντα Copilot Chat.

## REST

Για συμπερασμό στο cloud, χρησιμοποιήστε από προεπιλογή ένα διακριτικό Entra μικρής διάρκειας. Στο bash, με το Azure CLI εγκατεστημένο και με ενεργή σύνδεση:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Για συνομιλία πολλών γύρων, στείλτε τα μηνύματα χρήστη και βοηθού της συνομιλίας όπως φαίνεται στο παράδειγμα Python. Για ροή αποκρίσεων, προσθέστε το `"stream": true` στο σώμα JSON και χρησιμοποιήστε το `curl --no-buffer`.

Για τη ρητή εναλλακτική χρήση κλειδιού API, αντικαταστήστε την κεφαλίδα bearer με `-H "api-key: $FOUNDRY_API_KEY"`. Μην εμφανίζετε διακριτικά και μην ενεργοποιείτε την παρακολούθηση εντολών κελύφους. Για τοπικό συμπερασμό, χρησιμοποιήστε τα `FOUNDRY_LOCAL_ENDPOINT` και `FOUNDRY_LOCAL_MODEL` και παραλείψτε εντελώς την κεφαλίδα ελέγχου ταυτότητας.

## Υπεύθυνη χρήση και αναφορές

Η έξοδος του μοντέλου μπορεί να είναι λανθασμένη. Ελέγξτε το παραγόμενο περιεχόμενο και διαμορφώστε τα φίλτρα περιεχομένου της ανάπτυξης cloud σύμφωνα με τις απαιτήσεις σας.

- [Τρέχοντα πρότυπα μετάβασης στο OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, διαχείριση εκδόσεων, εύρος διακριτικού και RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Εντολή διακριτικού Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Εντολές Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->