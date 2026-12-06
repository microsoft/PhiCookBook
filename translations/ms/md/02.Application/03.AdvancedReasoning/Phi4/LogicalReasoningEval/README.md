# Menilai penaakulan deduktif dan abduktif dengan Phi-4-mini-reasoning

Contoh ini mengukur sejauh mana Phi-4-mini-reasoning mengendalikan penaakulan **logik**, berbeza dengan matematik, dan menunjukkan cara untuk mengetahui *di mana* ia gagal. Ia menggunakan dua penanda aras kecil, terbuka yang dibina daripada fakta dan peraturan sintetik:

| Tugasan | Soalan | Set Data |
|---|---|---|
| **Deduktif** | Diberi fakta dan peraturan, adakah sesuatu pernyataan Benar atau Salah? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), kedalaman 2-5 (MIT) |
| **Abduktif** | Diberi fakta, peraturan dan pemerhatian yang tidak mengikut, yang manakah satu fakta yang hilang menjelaskannya? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

Kod penilaian berkomunikasi dengan mana-mana **titik akhir yang serasi dengan OpenAI**, jadi kod ini boleh dijalankan tanpa perubahan terhadap [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM atau penggunaan Microsoft Foundry.

## Fail

| Fail | Apa yang dilakukannya |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Panduan langkah demi langkah: pilih endpoint, muat data, jalankan, baca pecahan ketepatan dan kesilapan (80 item, beberapa minit pada satu GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Memuat data, arahan, parsing jawapan, penilaian dan klasifikasi kesilapan. Juga alat baris perintah untuk larian yang lebih besar |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Mula cepat

Jalankan mula pantas dari folder sumber kanonik repositori `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`. Folder ini mengandungi `reasoning_eval.py` dan `requirements.txt`. Gunakan folder tersebut sebagai direktori kerja kernel notebook setempat.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Untuk Foundry Local atau Ollama, lihat sel pertama dalam buku nota. Fail ujian dimuat turun sekali dari sumber di atas dan disimpan dalam cache di `./data`. Sampel diambil dengan benih tetap, jadi setiap model melihat item yang sama.

## Keputusan

Larian penuh: 200 item deduktif (50 setiap kedalaman, seimbang Benar/Palsu) dan 200 item abduktif (100 Haiwan, 100 Orang), disajikan dengan vLLM pada satu A100.

* **Phi-4-mini-reasoning**: tetapan pensampelan dari kad model (suhu 0.8, top-p 0.95), `max_tokens` 12288, purata ± std lebihan 3 larian.
* **Phi-4-mini-instruct**: arahan sama, pengekodan tamak, `max_tokens` 4096, 1 larian, termasuk sebagai garis dasar bukan alasan.

| Slice | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktif (semua)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktif / Haiwan | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktif / Orang | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktif (semua)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktif / kedalaman 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktif / kedalaman 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktif / kedalaman 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktif / kedalaman 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktif / peraturan **dengan negasi** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktif / peraturan tanpa penafian | 107 | 89.4 ± 1.9 | 90.7 |

Ini adalah sampel kecil (n = 50 setiap kedalaman), jadi anggap perbezaan beberapa mata sebagai hingar.

### Apa yang nombor tunjukkan

1. **Abduksi ialah di mana model penalaran jelas membantu** (+24 mata). Kegagalan utama model arahan bukanlah tekaan salah. Dalam 52 daripada 200 kes ia menjawab `None`, menegaskan pemerhatian sudah mengikuti dan menolak premis tugasan. Phi-4-mini-penalaran hampir tidak pernah melakukan ini.
2. **Penafian adalah titik lemah bagi deduksi.** Tanpa penafian, kedua-dua model hampir 90%. Dengan peraturan seperti `If someone is not big then they are poor`, yang mesti dibaca di bawah asumsi dunia tertutup (*tidak boleh diperoleh* bermakna *palsu*), Phi-4-mini-penalaran jatuh ke 56%, hampir sama dengan kebarangkalian rawak. Jejak menunjukkan ia mencampurkan bacaan dunia tertutup dan terbuka ("kucing mungkin tidak kuat") dalam satu rantai.
3. **Berfikir lebih lama adalah tanda amaran.** Sepanjang tiga larian, panjang penyelesaian median jawapan *salah* adalah 2.6× lebih panjang daripada yang betul pada item deduktif (3,912 berbanding 1,516 token) dan 4.2× pada item abduktif (7,076 berbanding 1,667). Bajet token adalah isyarat keyakinan murah: jejak yang panjang patut dilihat semula atau dicuba semula.
4. **Potongan jarang berlaku pada 12k token** (4-8 daripada 400 setiap larian). Dengan bajet `max_tokens` yang lebih kecil, ia menjadi sumber ralat sebenar, jadi periksa `finish_reason` sebelum menyalahkan model. Respons yang dipotong pada `max_tokens` hanya dikira jika ia sudah menulis baris jawapan terakhirnya.
5. **Parse secara defensif.** Dalam 2-5% respons, Phi-4-mini-penalaran menutup penalarannya dengan tag yang tidak betul (contohnya `</roll`) dan kemudian memberi baris `Final answer:` normal. Penganalisis membaca baris jawapan terakhir dan bukannya bergantung kepada `</think>` yang betul, dan mereka berfungsi sama ada pelayan mengembalikan tag pembuka `<think>` atau tidak.

## Jenis ralat

`reasoning_eval.py` melabelkan setiap jawapan salah, jadi anda boleh mengira mod kegagalan daripada membaca 400 jejak:

| Tugasan | Jenis ralat | Maksud |
|---|---|---|
| deduktif | `false_positive` / `false_negative` | menjawab Benar untuk kenyataan Palsu / Palsu untuk kenyataan Benar |
| abduktif | `wrong_attribute` | entiti betul, sifat salah |
| abduktif | `wrong_entity` | fakta tentang entiti lain |
| abduktif | `restated_known_fact` | "menjelaskan" pemerhatian dengan fakta yang sudah ada dalam konteks |
| abduktif | `denied_missing_fact` | menjawab "Tiada", mendakwa pemerhatian sudah mengikuti |
| kedua-dua | `truncated` / `no_answer` | berhenti di `max_tokens`, atau tiada baris akhir yang boleh diparse |

## Menyesuaikan sampel

* **Model lain**: tukar `MODEL` (atau `--model`). Penalaran Phi-4, Phi-4-penalaran-plus dan titik semakan halus berfungsi selagi mereka dihidangkan di belakang API yang serasi dengan OpenAI.
* **Data anda sendiri**: tulis pemuat yang memulangkan objek `Example` (`context`, `question`, `answer`). Arahan, penganalisis dan laporan kekal sama.
* **Larian yang lebih besar**: tingkatkan `per_depth` / `per_domain`. Setiap kedalaman PARARULE-Plus mempunyai kira-kira 2,700 item ujian dan setiap domain AbductionRules kira-kira 600 konteks.

## Had

* Data berasaskan peraturan sintetis memeriksa pematuhan peraturan, bukan pengetahuan dunia. Jangan baca skor sebagai kebolehan penalaran umum.
* Penilaian abduktif adalah padanan tepat selepas penormalan. Bahagian *Simple* mempunyai satu penjelasan sah bagi setiap pemerhatian, yang menjadikannya adil, tetapi bahagian yang berkacau memerlukan pemeriksa yang mengesahkan sama ada fakta yang diramalkan sebenarnya merangkumi pemerhatian.
* Keputusan di atas datang dari satu templat arahan. Pemilihan perkataan arahan mempengaruhi kedua-dua model, terutamanya bagaimana andaian dunia tertutup diterangkan.

## Rujukan

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock dan Jiamou Liu. 2022. *Penalaran Deduktif Berbilang Langkah Ke Atas Bahasa Semula Jadi: Kajian Empirik mengenai Penggeneralan Di Luar Taburan.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann dan Michael Witbrock. 2022. *AbductionRules: Melatih Transformer untuk Menjelaskan Input Tidak Dijangka.* Penemuan ACL 2022.
* [Kad model Phi-4-mini-penalaran](https://huggingface.co/microsoft/Phi-4-mini-reasoning) dan [laporan teknikal](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->