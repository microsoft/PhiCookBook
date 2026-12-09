# Visual Studio Code এর জন্য ফাই কোড সহকারী

একটি Copilot Chat অংশগ্রহণকারী তৈরি করুন যা পাঠ্য বা চার্টের ছবির থেকে কোড তৈরি করে। ডিফল্ট প্রদানকারী হল Microsoft Foundry Models; Microsoft Foundry Local অপশনাল অন-ডিভাইস প্রদানকারী।

এই নমুনাটি পূর্বে GitHub Models ব্যবহার করত, যা জুলাই ২০২৬-এ অবসান হয়।

## প্রয়োজনীয়তা

Node.js 22 LTS, npm এবং Visual Studio Code 1.102 বা তার পরবর্তী সংস্করণ GitHub Copilot Chat অ্যাক্সেস সহ ইনস্টল করুন। পিন করা SDK-গুলোতে Node.js 22 প্রয়োজন, এক্সটেনশন হোস্টেও। `/help` কমান্ডটি Copilot মডেল ব্যবহার করে; `/gen` ও `/image` কমান্ডগুলো আপনার নির্বাচিত Foundry প্রদানকারী ব্যবহার করে।

ক্লাউড ইনফারেন্সের জন্য আপনার দরকার: একটি Azure সাবস্ক্রিপশন, একটি Foundry রিসোর্স ও প্রকল্প, উপযুক্ত পাঠ্য ও ভিশন মডেল ডিপ্লয়মেন্ট, Azure CLI, এবং রিসোর্সে **Cognitive Services OpenAI User** অ্যাক্সেস। ডিপ্লয়মেন্ট, RBAC, Entra ID প্রমাণীকরণ, মডেল ম্যাপিং, লোকাল ইনস্টলেশন, হার্ডওয়্যার এবং Codespaces নির্দেশনার জন্য [শেয়ার করা Foundry সেটআপ](../../../../README-foundry.md) অনুসরণ করুন।

## কনফিগার করুন এবং চালান

1. একটি টার্মিনালে, আপনার চেকআউট থেকে এই ফোল্ডারটি খুলুন:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. আপনার রিসোর্স এন্ডপয়েন্ট এবং ডিপ্লয়মেন্ট নামের সাথে `.env` সম্পাদনা করুন। `MODEL_PROVIDER=foundry` এবং `FOUNDRY_AUTH=entra` রাখুন। এই পরিবেশে `az login` দিয়ে সাইন ইন করুন। ডিবাগার `.env` পড়ে; কী VS Code সেটিংসে সংরক্ষণ হয় না। v1 এন্ডপয়েন্টে তারিখ নির্দিষ্ট API-সংস্করণ সেটিংসের প্রয়োজন নেই।
3. এই ফোল্ডারটি VS Code এ খুলুন। `npm run compile` চালান, তারপর **F5** চাপুন Extension Development Host লঞ্চ করতে।
4. নতুন উইন্ডোতে Copilot Chat খুলুন এবং `@phicoding /help`, `@phicoding /gen Write a Python sorting function`, এবং `@phicoding /image https://YOUR-HOST/chart.png` চেষ্টা করুন। অ-সংবেদনশীল নমুনা ডেটাসহ একটি প্রাপ্য PNG বা JPG URL ব্যবহার করুন।

কী প্রমাণীকরণের জন্য শুধুমাত্র প্রয়োজন হলে, আপনার উপেক্ষিত `.env` এ স্পষ্টভাবে `FOUNDRY_AUTH=api-key` এবং `FOUNDRY_API_KEY` সেট করুন। ফাইলটি কখনোই কমিট করবেন না।

## Foundry Local ব্যবহার করুন

CLI ইনস্টল করুন এবং [লোকাল সেটআপ](../../../../README-foundry.md#লোকাল-ইনফারেন্স-সেটআপ-করুন) অনুযায়ী ক্যাটালগ পরীক্ষা করুন। `foundry server start`, `foundry model load phi-4-mini`, `foundry server status`, এবং `foundry model list --loaded --verbose` চালান। `.env` আপডেট করুন:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

CLI আউটপুটে `PORT` এবং মডেল আইডি প্রতিস্থাপন করুন, তারপর Extension Development Host পুনরায় শুরু করুন। Phi-4-mini শুধুমাত্র পাঠ্য। `/image` এর জন্য একটি মডেল লোড করুন যার `foundry model info` আউটপুট ভিশন সাপোর্ট নিশ্চিত করে, যেমন উপলব্ধ থাকলে `qwen3.5-9b`, এবং `FOUNDRY_LOCAL_VISION_MODEL` এর পূর্ণ লোড করা ID সেট করুন। এর ছাড়া এই কমান্ড কনফিগারেশন অনুপস্থিত বলে রিপোর্ট করবে, ছবিগুলো পাঠ্য মডেল বা ক্লাউডে পাঠাবে না।

## নমুনাটি পরীক্ষা করুন

```powershell
npm run test:unit
npm run lint
npm run package
```

ইউনিট টেস্টগুলো কারখানা এবং তিনটি কমান্ড হ্যান্ডলারকে একটি মক লোকাল HTTP এন্ডপয়েন্ট ও মক VS Code API সহ পরীক্ষা করে। এগুলো প্রকৃত মডেল ইনফারেন্স বা প্রকৃত Copilot সেশনের প্রমান নয়। উল্লিখিত তিনটি কমান্ড ম্যানুয়ালি চালান আপনার ডিপ্লয়মেন্ট ও লোকাল মডেলের বিরুদ্ধে তৈরি আউটপুট পরীক্ষা করতে। `/gen` এবং `/image` কোড ফেরত দেয়; তারা তৈরি ফাংশন চালায় না।

[স্ক্রিনশট প্রয়োজন: Entra-প্রমাণীকৃত Foundry কনফিগারেশন এবং /gen আউটপুট।]

[স্ক্রিনশট প্রয়োজন: Foundry Local ভিশন মডেল কনফিগারেশন এবং /image আউটপুট।]

## বাস্তবায়ন এবং রেফারেন্স

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) কমান্ড ও প্রম্পট ধরে রেখেছে। [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) প্রদানকারী নির্বাচন, প্রমাণপত্র ও মডেল নামগুলো কেন্দ্রীভূত করে। পুরনো টোকেন সেটিংস সরানো হয়েছে।

[OpenAI SDK মাইগ্রেশন গাইড](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 প্রমাণীকরণ রেফারেন্স](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI রেফারেন্স](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) এবং [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) দেখুন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->