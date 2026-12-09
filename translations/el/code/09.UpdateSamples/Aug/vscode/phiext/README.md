# Βοηθός προγραμματισμού Phi για το Visual Studio Code

Δημιουργήστε έναν συμμετέχοντα Copilot Chat που παράγει κώδικα από κείμενο ή από εικόνα γραφήματος. Το Microsoft Foundry Models είναι ο προεπιλεγμένος πάροχος· το Microsoft Foundry Local είναι ο προαιρετικός πάροχος στη συσκευή.

Αυτό το παράδειγμα χρησιμοποιούσε προηγουμένως το GitHub Models, το οποίο αποσύρθηκε τον Ιούλιο του 2026.

## Προαπαιτούμενα

Εγκαταστήστε τα Node.js 22 LTS, npm και Visual Studio Code 1.102 ή νεότερη έκδοση, με πρόσβαση στο GitHub Copilot Chat. Τα SDK με καθορισμένη έκδοση απαιτούν Node.js 22, ακόμη και στο περιβάλλον εκτέλεσης της επέκτασης. Η εντολή `/help` χρησιμοποιεί μοντέλο Copilot· οι εντολές `/gen` και `/image` χρησιμοποιούν τον πάροχο Foundry που έχετε επιλέξει.

Για συμπερασμό στο cloud, χρειάζεστε μια συνδρομή Azure, έναν πόρο και ένα έργο Foundry, συμβατές αναπτύξεις μοντέλων κειμένου και όρασης, το Azure CLI και πρόσβαση **Cognitive Services OpenAI User** στον πόρο. Ακολουθήστε την [κοινή ρύθμιση Foundry](../../../../README-foundry.md) για οδηγίες σχετικά με την ανάπτυξη, το RBAC, τον έλεγχο ταυτότητας με Entra ID, τις αντιστοιχίσεις μοντέλων, την τοπική εγκατάσταση, το υλικό και το Codespaces.

## Ρύθμιση και εκτέλεση

1. Σε ένα τερματικό, ανοίξτε αυτόν τον φάκελο από το τοπικό αντίγραφο του αποθετηρίου σας:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Επεξεργαστείτε το `.env` με το endpoint του πόρου σας και τα ονόματα των αναπτύξεων. Διατηρήστε τα `MODEL_PROVIDER=foundry` και `FOUNDRY_AUTH=entra`. Συνδεθείτε με `az login` σε αυτό το περιβάλλον. Το πρόγραμμα εντοπισμού σφαλμάτων διαβάζει το `.env`· τα κλειδιά δεν αποθηκεύονται στις ρυθμίσεις του VS Code. Το endpoint v1 δεν απαιτεί ρύθμιση έκδοσης API με ημερομηνία.
3. Ανοίξτε αυτόν τον φάκελο στο VS Code. Εκτελέστε το `npm run compile` και έπειτα πατήστε **F5** για να εκκινήσετε το Extension Development Host.
4. Στο νέο παράθυρο, ανοίξτε το Copilot Chat και δοκιμάστε τα `@phicoding /help`, `@phicoding /gen Write a Python sorting function` και `@phicoding /image https://YOUR-HOST/chart.png`. Χρησιμοποιήστε ένα προσβάσιμο URL PNG ή JPG που περιέχει μη ευαίσθητα δεδομένα δείγματος.

Μόνο όταν απαιτείται έλεγχος ταυτότητας με κλειδί, ορίστε ρητά τα `FOUNDRY_AUTH=api-key` και `FOUNDRY_API_KEY` στο `.env` που εξαιρείται από τον έλεγχο εκδόσεων. Μην κάνετε ποτέ commit το αρχείο.

## Χρήση του Foundry Local

Εγκαταστήστε το CLI και εξετάστε τον κατάλογο όπως περιγράφεται στην [τοπική ρύθμιση](../../../../README-foundry.md#set-up-local-inference). Εκτελέστε τα `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` και `foundry model list --loaded --verbose`. Ενημερώστε το `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Αντικαταστήστε το `PORT` και το αναγνωριστικό μοντέλου με τις τιμές εξόδου του CLI και έπειτα επανεκκινήστε το Extension Development Host. Το Phi-4-mini υποστηρίζει μόνο κείμενο. Για το `/image`, φορτώστε ένα μοντέλο του οποίου η έξοδος `foundry model info` επιβεβαιώνει υποστήριξη όρασης, για παράδειγμα το `qwen3.5-9b` όπου είναι διαθέσιμο, και ορίστε το `FOUNDRY_LOCAL_VISION_MODEL` στο πλήρες αναγνωριστικό του φορτωμένου μοντέλου. Χωρίς αυτή τη ρύθμιση, η εντολή αναφέρει ότι λείπει η διαμόρφωση, αντί να στείλει εικόνες σε μοντέλο κειμένου ή στο cloud.

## Έλεγχος του παραδείγματος

```powershell
npm run test:unit
npm run lint
npm run package
```

Οι δοκιμές μονάδας ελέγχουν το factory και τους χειριστές και των τριών εντολών με ένα εικονικό τοπικό endpoint HTTP και ένα εικονικό API VS Code. Δεν αποτελούν απόδειξη πραγματικού συμπερασμού μοντέλου ή πραγματικής συνεδρίας Copilot. Εκτελέστε μη αυτόματα και τις τρεις παραπάνω εντολές στις αναπτύξεις και στα τοπικά μοντέλα σας για να ελέγξετε το παραγόμενο αποτέλεσμα. Τα `/gen` και `/image` επιστρέφουν κώδικα· δεν εκτελούν τις παραγόμενες συναρτήσεις.

[ΑΠΑΙΤΕΙΤΑΙ ΣΤΙΓΜΙΟΤΥΠΟ ΟΘΟΝΗΣ: Διαμόρφωση Foundry με έλεγχο ταυτότητας Entra και έξοδος του /gen.]

[ΑΠΑΙΤΕΙΤΑΙ ΣΤΙΓΜΙΟΤΥΠΟ ΟΘΟΝΗΣ: Διαμόρφωση μοντέλου όρασης Foundry Local και έξοδος του /image.]

## Υλοποίηση και αναφορές

Το [extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) διατηρεί τις εντολές και τα μηνύματα προτροπής. Το [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) συγκεντρώνει την επιλογή παρόχου, τα διαπιστευτήρια και τα ονόματα μοντέλων. Οι παλιές ρυθμίσεις διακριτικών έχουν καταργηθεί.

Δείτε τον [οδηγό μετάβασης στο OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), την [αναφορά ελέγχου ταυτότητας v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), την [αναφορά CLI του Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) και το [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**: Η μετάφραση έγινε με τη βοήθεια τεχνητής νοημοσύνης. Σε περίπτωση διαφοράς, ισχύει το αγγλικό πρωτότυπο.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->