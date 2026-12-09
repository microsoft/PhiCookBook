# AGENTS.md

## Projeye Genel Bakış

PhiCookBook, Microsoft'un Phi Küçük Dil Modeli ailesiyle çalışmaya yönelik uygulamalı örnekler, öğreticiler ve belgeler içeren kapsamlı bir yemek kitabı deposudur (SLM'ler). Depo; çıkarım, ince ayar, niceleme, RAG uygulamaları ve farklı platformlar ile çerçevelerde çok modlu uygulamalar dahil olmak üzere çeşitli kullanım örneklerini gösterir.

**Temel Teknolojiler:**
- **Diller:** Python, C#/.NET, JavaScript/Node.js
- **Çerçeveler:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platformlar:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Model Türleri:** Phi-3, Phi-3.5, Phi-4 (metin, görüntü, çok modlu ve akıl yürütme çeşitleri)

**Depo Yapısı:**
- `/code/` - Çalışan kod örnekleri ve örnek uygulamalar
- `/md/` - Ayrıntılı belgeler, öğreticiler ve nasıl yapılır kılavuzları  
- `/translations/` - Çok dilli çeviriler (Otomatik iş akışıyla 50'den fazla dil)
- `/.devcontainer/` - Geliştirme kapsayıcısı yapılandırması (Ollama ile Python 3.12)

## Geliştirme Ortamını Kurma

### GitHub Codespaces veya Dev Containers Kullanma (Önerilen)

1. GitHub Codespaces'te açın (en hızlı):
   - README'deki "Open in GitHub Codespaces" rozetine tıklayın
   - Kapsayıcı, Python 3.12 ve Phi-3 içeren Ollama ile otomatik yapılandırılır

2. VS Code Dev Containers'ta açın:
   - README'deki "Open in Dev Containers" rozetini kullanın
   - Kapsayıcı için ana makinede en az 16 GB bellek gerekir

### Yerel Kurulum

**Önkoşullar:**
- Python 3.12 veya üzeri
- .NET 8.0 SDK (C örnekleri için# örnekler)
- Node.js 18+ ve npm (JavaScript örnekleri için)
- Önerilen en az RAM: 16 GB

**Yükleme:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Python Örnekleri İçin:**
Belirli örnek dizinlerine gidin ve bağımlılıkları yükleyin:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**.NET Örnekleri İçin:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**JavaScript İçin/Web Örnekleri:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Depo Düzeni

### Kod Örnekleri (`/code/`)

- **01.Introduce/** - Temel tanıtımlar ve başlangıç örnekleri
- **03.Finetuning/** ve **04.Finetuning/** - Çeşitli yöntemlerle ince ayar örnekleri
- **03.Inference/** - Farklı donanımlarda çıkarım örnekleri (AIPC, MLX)
- **06.E2E/** - Uçtan uca uygulama örnekleri
- **07.Lab/** - Laboratuvar/deneysel uygulamalar
- **08.RAG/** - Getirme Destekli Üretim örnekleri
- **09.UpdateSamples/** - En son güncellenen örnekler

### Belgeler (`/md/`)

- **01.Introduction/** - Giriş kılavuzları, ortam kurulumu, platform kılavuzları
- **02.Application/** - Türe göre düzenlenmiş uygulama örnekleri (Metin, Kod, Görüntü, Ses vb.)
- **02.QuickStart/** - Microsoft Foundry ve OpenAI SDK için hızlı başlangıç kılavuzları (`GitHubModel_QuickStart.md` GitHub Models kullanımdan kaldırıldıktan sonra taşındı)
- **03.FineTuning/** - İnce ayar belgeleri ve öğreticiler
- **04.HOL/** - Uygulamalı laboratuvarlar (.NET örneklerini içerir)

### Dosya Biçimleri

- **Jupyter Notebooks (`.ipynb`)** - README'de 📓 ile işaretlenmiş etkileşimli Python öğreticileri
- **Python Betikleri (`.py`)** - Bağımsız Python örnekleri
- **C# Projeleri (`.csproj`, `.sln`)** - .NET uygulamaları ve örnekleri
- **JavaScript (`.js`, `package.json`)** - Web tabanlı ve Node.js örnekleri
- **Markdown (`.md`)** - Belgeler ve kılavuzlar

## Örneklerle Çalışma

### Jupyter Notebooks Çalıştırma

Örneklerin çoğu Jupyter notebook olarak sunulur:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Python Betiklerini Çalıştırma

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### .NET Örneklerini Çalıştırma

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Veya çözümün tamamını derleyin:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### JavaScript'i Çalıştırma/Web Örnekleri

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Test

Bu depo, birim testleri olan geleneksel bir yazılım projesi yerine örnek kod ve öğreticiler içerir. Doğrulama genellikle şu yollarla yapılır:

1. **Örnekleri çalıştırma** - Her örnek hatasız çalışmalıdır
2. **Çıktıları doğrulama** - Model yanıtlarının uygun olduğunu kontrol edin
3. **Öğreticileri izleme** - Adım adım kılavuzlar, belgelerde açıklandığı şekilde çalışmalıdır

**Yaygın doğrulama yaklaşımı:**
- Örneklerin hedef ortamda çalıştığını test edin
- Bağımlılıkların doğru yüklendiğini doğrulayın
- Model indirme işleminin/başarıyla yüklendiğini kontrol edin
- Beklenen davranışın belgelerle eşleştiğini doğrulayın

## Kod Stili ve Kurallar

### Genel İlkeler

- Örnekler anlaşılır, iyi açıklamalı ve eğitici olmalıdır
- Dile özgü kurallara uyun (Python için PEP 8, C# .NET için standartları)
- Örnekleri, belirli Phi modeli özelliklerini göstermeye odaklı tutun
- Temel kavramları ve modele özgü parametreleri açıklayan yorumlar ekleyin

### Belge Standartları

**URL Biçimlendirme:**
- Kullanın `[text](../../url)` fazladan boşluk içermeyen biçimi
- Göreli bağlantılar: Şunu kullanın `./` geçerli dizin için, `../` üst dizin için
- URL'lerde ülkeye özgü yerel ayarlar kullanmayın (şunlardan kaçının `/en-us/`, `/en/`)

**Görseller:**
- Tüm görselleri şu dizinde saklayın: `/imgs/` dizini
- İngilizce karakterler, sayılar ve tireler içeren açıklayıcı adlar kullanın
- Örnek: `phi-3-architecture.png`

**Markdown Dosyaları:**
- Gerçekten çalışan örneklere şurada başvurun: `/code/` dizini
- Belgeleri kod değişiklikleriyle eş zamanlı tutun
- README'deki Jupyter notebook bağlantılarını işaretlemek için 📓 emojisini kullanın

### Dosya Düzeni

- Kod örnekleri şurada: `/code/` konuya göre düzenlenmiştir/özellik
- Belgeler şurada: `/md/` uygunsa kod yapısını yansıtır
- İlgili dosyaları (notebook'lar, betikler, yapılandırmalar) alt dizinlerde bir arada tutun

## Çekme İsteği Kuralları

### Göndermeden Önce

1. **Depoyu çatallayın** hesabınıza
2. **Çekme isteklerini türe göre ayırın:**
   - Hata düzeltmelerini tek bir çekme isteğinde toplayın
   - Belge güncellemelerini başka bir çekme isteğine koyun
   - Yeni örnekleri ayrı çekme isteklerine koyun
   - Yazım hatası düzeltmeleri birleştirilebilir

3. **Birleştirme çakışmalarını giderin:**
   - Yerel dalınızı `main` değişiklik yapmadan önce güncelleyin
   - Üst depoyla sık sık eşitleyin

4. **Çeviri Çekme İstekleri:**
   - Klasördeki TÜM dosyaların çevirilerini içermelidir
   - Kaynak dille tutarlı bir yapıyı koruyun

### Gerekli Kontroller

Çekme isteklerinde doğrulama için GitHub iş akışları otomatik olarak çalıştırılır:

1. **Göreli yol doğrulaması** - Tüm dahili bağlantılar çalışmalıdır
   - Bağlantıları yerel olarak test edin: VS Code'da Ctrl+Tıklama
   - VS Code'un yol önerilerini kullanın (`./` veya `../`)

2. **URL yerel ayar denetimi** - Web URL'leri ülkeye özgü yerel ayarlar içermemelidir
   - Kaldırın `/en-us/`, `/en/`veya diğer dil kodlarını
   - Genel, uluslararası URL'ler kullanın

3. **Bozuk URL denetimi** - Tüm URL'ler 200 durumu döndürmelidir
   - Göndermeden önce bağlantıların erişilebilir olduğunu doğrulayın
   - Not: Bazı hatalar ağ kısıtlamalarından kaynaklanabilir

### Çekme İsteği Başlık Biçimi

```
[component] Brief description
```

Örnekler:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Yaygın Geliştirme Kalıpları

### Phi Modelleriyle Çalışma

**Model Yükleme:**
- Örneklerde çeşitli çerçeveler kullanılır: Transformers, ONNX Runtime, MLX, OpenVINO
- Modeller genellikle Hugging Face veya Azure'dan indirilir ya da Foundry Local ile yerel olarak çalıştırılır
- Modelin donanımınızla uyumluluğunu kontrol edin (CPU, GPU, NPU)

**Çıkarım Kalıpları:**
- Metin üretimi: Örneklerin çoğunda sohbet/instruct çeşitleri kullanılır
- Görüntü: Görüntüleri anlamak için Phi-3-vision ve Phi-4-multimodal
- Ses: Phi-4-multimodal ses girdilerini destekler
- Akıl yürütme: Gelişmiş akıl yürütme görevleri için Phi-4-reasoning çeşitleri

### Platforma Özgü Notlar

**Microsoft Foundry:**
- Azure aboneliği ve API anahtarları gerekir
- Bkz. `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (kullanımdan kaldırıldı):**
- GitHub Models 30 Temmuz 2026'da, beta SDK ise 26 Ağustos 2026'da kullanımdan kaldırıldı; bunları kullanan yeni örnekler eklemeyin `azure-ai-inference` SDK
- Şunu kullanın: `openai` Microsoft Foundry ile SDK (`https://<resource>.openai.azure.com/openai/v1/`) veya bunun yerine Foundry Local uç noktası
- Bkz. `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Yerel Çıkarım:**
- ONNX Runtime: Platformlar arası, eniyilenmiş çıkarım
- Ollama: Kolay yerel model yönetimi (geliştirme kapsayıcısında önceden yapılandırılmıştır)
- Apple MLX: Apple Silicon için eniyilenmiştir

## Sorun Giderme

### Yaygın Sorunlar

**Bellek Sorunları:**
- Phi modelleri önemli miktarda RAM gerektirir (özellikle görüntü/ve çok modlu çeşitleri)
- Kaynakları kısıtlı ortamlarda niceleme uygulanmış modeller kullanın
- Bkz. `/md/01.Introduction/04/QuantifyingPhi.md`

**Bağımlılık Çakışmaları:**
- Python örneklerinde belirli sürüm gereksinimleri olabilir
- Her örnek için sanal ortamlar kullanın
- Ayrı ayrı dosyaları kontrol edin: `requirements.txt` dosyalar

**Model İndirme Hataları:**
- Büyük modeller yavaş bağlantılarda zaman aşımına uğrayabilir
- Bulut ortamlarını kullanmayı değerlendirin (Codespaces, Azure)
- Hugging Face önbelleğini kontrol edin: `~/.cache/huggingface/`

**..NET Proje Sorunları:**
- .NET 8.0 SDK'nın yüklü olduğundan emin olun
- Kullanın `dotnet restore` derlemeden önce
- Bazı projelerde CUDA'ya özgü yapılandırmalar bulunur (Debug_Cuda)

**JavaScript/Web Örnekleri:**
- Uyumluluk için Node.js 18+ kullanın
- Sorun devam ederse temizleyip `node_modules` yeniden yükleyin
- WebGPU uyumluluğu sorunları için tarayıcı konsolunu kontrol edin

### Yardım Alma

- **Discord:** Microsoft Foundry Community Discord'a katılın
- **GitHub Sorunları:** Depodaki hataları ve sorunları bildirin
- **GitHub Tartışmaları:** Sorular sorun ve bilgi paylaşın

## Ek Bağlam

### Sorumlu Yapay Zekâ

Tüm Phi modeli kullanımları Microsoft'un Sorumlu Yapay Zekâ ilkelerine uygun olmalıdır:
- Adalet, güvenilirlik, güvenlik
- Gizlilik ve güvenlik  
- Kapsayıcılık, şeffaflık, hesap verebilirlik
- Üretim uygulamaları için Azure AI Content Safety kullanın
- Bkz. `/md/01.Introduction/01/01.AISafety.md`

### Çeviriler

- Otomatik GitHub Action ile 50'den fazla dil desteklenir
- Çeviriler şu dizindedir: `/translations/` dizini
- co-op-translator iş akışı tarafından yönetilir
- Çevrilmiş dosyaları elle düzenlemeyin (otomatik oluşturulur)

### Katkıda Bulunma

- Şu belgedeki yönergeleri izleyin: `CONTRIBUTING.md`
- Katkıda Bulunan Lisans Sözleşmesini kabul edin (CLA)
- Microsoft Açık Kaynak Davranış Kuralları'na uyun
- Güvenlik bilgilerini ve kimlik bilgilerini commit'lerden uzak tutun

### Çok Dilli Destek

Bu, aşağıdaki dillerde örnekler içeren çok dilli bir depodur:
- **Python** ML/AI iş akışları, Jupyter notebook'ları, ince ayar
- **C#/.NET** Kurumsal uygulamalar, ONNX Runtime entegrasyonu
- **JavaScript** Web tabanlı yapay zekâ, WebGPU ile tarayıcıda çıkarım

Kullanım durumunuza ve dağıtım hedefinize en uygun dili seçin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->