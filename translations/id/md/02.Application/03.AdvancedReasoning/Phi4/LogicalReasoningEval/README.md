# Mengevaluasi penalaran deduktif dan abduktif dengan Phi-4-mini-reasoning

Contoh ini mengukur seberapa baik Phi-4-mini-reasoning menangani penalaran **logis**, berbeda dengan matematika, dan menunjukkan cara mengetahui *di mana* ia gagal. Ini menggunakan dua tolok ukur kecil dan terbuka yang dibangun dari fakta dan aturan sintetis:

| Tugas | Pertanyaan | Dataset |
|---|---|---|
| **Deduktif** | Diberikan fakta dan aturan, apakah sebuah pernyataan Benar atau Salah? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), kedalaman 2-5 (MIT) |
| **Abduktif** | Diberikan fakta, aturan, dan sebuah pengamatan yang tidak mengikuti, fakta tunggal apa yang hilang dan menjelaskannya? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

Kode evaluasi berkomunikasi dengan endpoint apa pun yang **kompatibel dengan OpenAI**, sehingga dapat berjalan tanpa perubahan pada deployment [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM, atau Microsoft Foundry.

## Berkas

| Berkas | Fungsinya |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Panduan langkah-demi-langkah: pilih endpoint, muat data, jalankan, baca rincian akurasi dan kesalahan (80 item, beberapa menit dengan satu GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Memuat data, prompt, parsing jawaban, penilaian, dan klasifikasi kesalahan. Juga alat baris perintah untuk menjalankan yang lebih besar |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Memulai dengan cepat

Jalankan panduan mulai cepat dari folder sumber kanonis repositori `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`. Folder tersebut berisi `reasoning_eval.py` dan `requirements.txt`. Gunakan folder tersebut sebagai direktori kerja kernel notebook yang dilokalkan.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Untuk Foundry Local atau Ollama, lihat sel pertama notebook. Berkas uji diunduh sekali dari sumber di atas dan disimpan di cache di `./data`. Sampel diambil dengan seed tetap, sehingga setiap model melihat item yang sama.

## Hasil

Jalankan penuh: 200 item deduktif (50 per kedalaman, seimbang True/False) dan 200 item abduktif (100 Hewan, 100 Orang), dilayani dengan vLLM pada satu A100.

* **Phi-4-mini-reasoning**: pengaturan sampling dari kartu model (temperature 0.8, top-p 0.95), `max_tokens` 12288, rata-rata ± std dari 3 kali run.
* **Phi-4-mini-instruct**: prompt sama, decoding greedy, `max_tokens` 4096, 1 kali run, disertakan sebagai baseline non-reasoning.

| Irisan | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktif (semua)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktif / Hewan | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktif / Orang | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktif (semua)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktif / kedalaman 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktif / kedalaman 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktif / kedalaman 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktif / kedalaman 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktif / aturan **dengan negasi** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktif / aturan tanpa negasi | 107 | 89.4 ± 1.9 | 90.7 |

Ini adalah sampel kecil (n = 50 per kedalaman), jadi perlakukan perbedaan beberapa poin sebagai noise.

### Apa arti angka-angka tersebut

1. **Abduksi adalah tempat model penalaran sangat membantu** (+24 poin). Kegagalan utama model instruksi bukan menebak salah. Dalam 52 dari 200 kasus ia menjawab `None`, bersikeras bahwa pengamatan sudah mengikuti dan menolak premis tugas. Phi-4-mini-reasoning hampir tidak pernah melakukan ini.
2. **Negasi adalah titik lemah untuk deduksi.** Tanpa negasi, kedua model hampir mencapai 90%. Dengan aturan seperti `If someone is not big then they are poor`, yang harus dibaca di bawah asumsi closed-world (*tidak dapat diturunkan* berarti *salah*), Phi-4-mini-reasoning turun ke 56%, hampir kebetulan. Jejaknya menunjukkan campuran pembacaan closed- dan open-world ("kucing mungkin tidak kuat") dalam satu rantai.
3. **Berpikir lebih lama adalah tanda peringatan.** Dalam tiga kali run, median panjang penyelesaian jawaban *salah* adalah 2,6× dari yang benar pada item deduktif (3,912 vs 1,516 token) dan 4,2× pada item abduktif (7,076 vs 1,667). Anggaran token adalah sinyal kepercayaan murah: jejak panjang layak untuk dilihat ulang atau dicoba lagi.
4. **Pemotongan jarang terjadi pada 12k token** (4-8 dari 400 per run). Dengan anggaran `max_tokens` yang lebih kecil, ini menjadi sumber kesalahan nyata, jadi periksa `finish_reason` sebelum menyalahkan model. Respons yang terpotong di `max_tokens` hanya dihitung jika sudah menulis baris jawaban akhir.
5. **Parsing harus defensif.** Dalam 2-5% respons, Phi-4-mini-reasoning menutup penalarannya dengan tag yang salah format (misalnya `</roll`) kemudian memberikan baris `Final answer:` normal. Parser membaca baris jawaban terakhir daripada mengandalkan `</think>` yang terformat baik, dan bekerja baik jika server mengembalikan tag pembuka `<think>` atau tidak.

## Jenis kesalahan

`reasoning_eval.py` memberi label setiap jawaban salah, sehingga Anda bisa menghitung mode kegagalan daripada membaca 400 jejak:

| Tugas | Jenis kesalahan | Artinya |
|---|---|---|
| deduktif | `false_positive` / `false_negative` | menjawab True untuk pernyataan False / False untuk True |
| abduktif | `wrong_attribute` | entitas benar, properti salah |
| abduktif | `wrong_entity` | fakta tentang entitas berbeda |
| abduktif | `restated_known_fact` | "menjelaskan" pengamatan dengan fakta sudah ada di konteks |
| abduktif | `denied_missing_fact` | menjawab "None", mengklaim pengamatan sudah mengikuti |
| kedua | `truncated` / `no_answer` | berhenti di `max_tokens`, atau tidak ada baris final yang bisa diparsing |

## Menyesuaikan sampel

* **Model lain**: ubah `MODEL` (atau `--model`). Phi-4-reasoning, Phi-4-reasoning-plus, dan checkpoint fine-tuned bekerja selama disajikan di belakang API kompatibel OpenAI.
* **Data Anda sendiri**: buat loader yang mengembalikan objek `Example` (`context`, `question`, `answer`). Prompt, parser, dan laporan tetap sama.
* **Jalankan lebih besar**: naikkan `per_depth` / `per_domain`. Setiap kedalaman PARARULE-Plus memiliki sekitar 2.700 item uji dan setiap domain AbductionRules sekitar 600 konteks.

## Keterbatasan

* Data berbasis aturan sintetis memeriksa kepatuhan aturan, bukan pengetahuan dunia. Jangan baca skor sebagai kemampuan penalaran umum.
* Penilaian abduktif adalah kecocokan tepat setelah normalisasi. Splits *Simple* memiliki satu penjelasan valid per pengamatan, menjaga keadilan, tapi splits yang membingungkan memerlukan pemeriksa yang memverifikasi apakah fakta yang diprediksi benar-benar menyiratkan pengamatan.
* Hasil di atas berasal dari satu template prompt. Pilihan kata prompt memengaruhi kedua model, terutama bagaimana asumsi closed-world dijelaskan.

## Referensi

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock dan Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann dan Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) dan [laporan teknis](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->