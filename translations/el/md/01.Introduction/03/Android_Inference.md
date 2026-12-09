# **Εκτέλεση συμπερασμάτων Phi-3 στο Android**

Ας εξερευνήσουμε πώς μπορείτε να εκτελέσετε συμπερασματολογία με το Phi-3-mini σε συσκευές Android. Το Phi-3-mini είναι μια νέα σειρά μοντέλων της Microsoft που επιτρέπει την ανάπτυξη Μεγάλων Γλωσσικών Μοντέλων (LLM) σε συσκευές αιχμής και συσκευές IoT.

## Semantic Kernel και συμπερασματολογία

Το [Semantic Kernel](https://github.com/microsoft/semantic-kernel) είναι ένα πλαίσιο εφαρμογών που σας επιτρέπει να δημιουργείτε εφαρμογές συμβατές με το Azure OpenAI Service, μοντέλα OpenAI, ακόμη και τοπικά μοντέλα. Αν δεν είστε εξοικειωμένοι με το Semantic Kernel, προτείνουμε να δείτε το [Cookbook του Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Πρόσβαση στο Phi-3-mini με το Semantic Kernel

Μπορείτε να το συνδυάσετε με τον σύνδεσμο Hugging Face στο Semantic Kernel. Ανατρέξτε σε αυτόν τον [δειγματικό κώδικα](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

Από προεπιλογή, αντιστοιχεί στο αναγνωριστικό μοντέλου στο Hugging Face. Ωστόσο, μπορείτε επίσης να συνδεθείτε σε έναν διακομιστή μοντέλου Phi-3-mini που έχει δημιουργηθεί τοπικά.

### Κλήση κβαντισμένων μοντέλων με το Ollama ή το LlamaEdge

Πολλοί χρήστες προτιμούν να χρησιμοποιούν κβαντισμένα μοντέλα για να εκτελούν μοντέλα τοπικά. Τα [Ollama](https://ollama.com/) και [LlamaEdge](https://llamaedge.com) επιτρέπουν σε μεμονωμένους χρήστες να καλούν διαφορετικά κβαντισμένα μοντέλα:

#### Ollama

Μπορείτε να εκτελέσετε απευθείας το `ollama run Phi-3` ή να το διαμορφώσετε για λειτουργία εκτός σύνδεσης δημιουργώντας ένα `Modelfile` με τη διαδρομή προς το αρχείο `.gguf`.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Δειγματικός κώδικας](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Αν θέλετε να χρησιμοποιείτε τα αρχεία `.gguf` ταυτόχρονα στο cloud και σε συσκευές αιχμής, το LlamaEdge είναι μια εξαιρετική επιλογή. Μπορείτε να ανατρέξετε σε αυτόν τον [δειγματικό κώδικα](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) για να ξεκινήσετε.

### Εγκατάσταση και εκτέλεση σε τηλέφωνα Android

1. **Κατεβάστε την εφαρμογή MLC Chat** (δωρεάν) για τηλέφωνα Android.
2. Κατεβάστε το αρχείο APK (148MB) και εγκαταστήστε το στη συσκευή σας.
3. Εκκινήστε την εφαρμογή MLC Chat. Θα δείτε μια λίστα μοντέλων AI, συμπεριλαμβανομένου του Phi-3-mini.

### Εκτέλεση του Phi-4-mini-reasoning με το LiteRT-LM

Το [Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) διατίθεται ως πακέτο int4 `.litertlm` που έχει μετατραπεί από την κοινότητα, για το περιβάλλον εκτέλεσης στη συσκευή [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) της Google. Σε Android εκτελείται σε CPU ή GPU μέσω της εφαρμογής [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (εισαγάγετε το πακέτο από το Hugging Face μέσα στην εφαρμογή) ή μέσω του API Kotlin του LiteRT-LM· το ίδιο πακέτο εκτελείται επίσης σε iOS, macOS, Linux και Windows. Η κάρτα μοντέλου παραθέτει τις μετρημένες ταχύτητες και τις εντολές εκτέλεσης.

Συνοπτικά, το Phi-3-mini ανοίγει συναρπαστικές δυνατότητες για τη γενετική AI σε συσκευές αιχμής και μπορείτε να αρχίσετε να εξερευνάτε τις δυνατότητές του στο Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->