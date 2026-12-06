# Microsoft Foundry ile taşınan Phi örneklerini çalıştırın

Bu örnekler varsayılan olarak Microsoft Foundry Modelleri ile OpenAI SDK&apos;yi veya cihazınızda Microsoft Foundry Local&apos;i kullanır. Bu örnek koleksiyonu daha önce Temmuz 2026&apos;da emekliye ayrılan GitHub Modellerini kullanıyordu.

## Bulut çıkarımı ayarlayın

1. Bir Azure aboneliği kullanın ve [Microsoft Foundry](https://ai.azure.com)&apos;de bir kaynak ve proje oluşturun. Bir sohbet modelini dağıtmak için [Foundry Modellerini Dağıtma](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models)&apos;yi izleyin. Görsel örnekler için görüntü destekli bir modeli de dağıtın.
2. Kaynak yöneticinizden, [v1 önkoşulları](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) bölümünde açıklandığı gibi, OpenAI v1 uç noktası için kimliğinize kaynak düzeyinde **Cognitive Services OpenAI User** izni vermesini isteyin. Sadece proje erişimi, kaynak düzeyinde çıkarım için yeterli değildir.
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)&apos;yi yükleyin ve `az login` ile oturum açın. Kaynağınızın bulunduğu aboneliği `az account set --subscription <subscription-id>` ile seçin.
4. Kaynağın dağıtım ayrıntılarından OpenAI uyumlu uç noktasını kopyalayın. Proje URL&apos;si veya eski çıkarım uç noktası yerine `https://<resource>.openai.azure.com/openai/v1/` veya `https://<resource>.services.ai.azure.com/openai/v1/` kullanın.
5. Not defteri sunucunuzu veya VS Code&apos;u başlatacak terminalde aşağıdaki değişkenleri ayarlayın. Yer tutucuları kaynak ve dağıtım adlarınızla değiştirin.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Bash&apos;te, aynı değişkenler için `export NAME="value"` kullanın. Yardımcılar `DefaultAzureCredential` ve `https://ai.azure.com/.default` ile yenileyici bir belirteç sağlayıcı kullanır. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), sürümünü URL&apos;ye yerleştirir: tarihli bir `api-version` sorgu parametresi gerekmez.

Ortamınız bir anahtar gerektiriyorsa, `FOUNDRY_AUTH=api-key`&apos;yi açıkça ayarlayın ve `FOUNDRY_API_KEY`&apos;yi işlem ortamı veya gizli bir depo üzerinden verin. Mevcut bir anahtar, Entra ID&apos;yi otomatik olarak geçersiz kılmaz. Anahtarları VS Code ayarlarına, not defterlerine, çıktı hücrelerine veya kaynak kontrolüne koymayın. [ortam şablonu](../../../code/.env.sample) sadece yer tutucular içerir; Python otomatik olarak işlem değişkenlerini okur, `.env` dosyalarını değil.

## Eşdeğer modeli seçin

Dağıtım adları sizin seçtiğiniz isimlerdir, katalog kimlikleri değildir. Bölgeye göre kullanılabilirlik ve dağıtım türleri değişir; örnek çalıştırmadan önce seçilen dağıtımın v1 Chat Completions API&apos;yi sunduğunu doğrulayın.

| Önceki model | Yapılandırılacak bulut dağıtımı | Yerel seçim |
|---|---|---|
| `Phi-3.5-mini-instruct` | Bir `Phi-4-mini-instruct` dağıtımı veya desteklenen metin sohbet muadili | `phi-4-mini` takma adı |
| `Phi-3.5-vision-instruct` | Bir `Phi-4-multimodal-instruct` dağıtımı veya desteklenen görüntü-girdi muadili | Görüntü desteği listelenmişse `qwen3.5-9b` gibi açıkça yapılandırılmış bir görsel model |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | İlgili akıl yürütme modelinin bir dağıtımı | Bir katalog akıl yürütme modeli; `phi-4-mini` sadece bir talimat tabanı olup akıl yürütme eşdeğeri yerine geçmez |

[Microsoft model kataloğu](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft), Phi&apos;nin giriş yeteneklerini belgeler. Yalnızca metin modelleri, görsel modellerin yerine geçemez. Copilot örneği işlev çağırma araçlarına sahip değildir: `/gen` ve `/image` sohbet istekleri gönderirken, `/help` VS Code Copilot dil modeli API&apos;sini kullanmaya devam eder.

> [!IMPORTANT]
> Bir atölye düzenlemeden önce [model emeklilik takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) kontrol edin. 4 Aralık 2026 itibarıyla kontrol edildiğinde, listelenen Phi-4 bulut tekliflerinin 17 Ocak 2027&apos;de emekliye ayrılması planlanmıştır. Bu eşlemeler mevcut yetenekleri tanımlar; süresiz kullanılabilirlik değildir. Önerilen Yönetilen Hesaplama yedeği bu fabrika için doğrudan bir resource-v1 uç noktası değildir. Mevcut, uyumlu bir bulut dağıtımı seçin ya da Foundry Local kullanın ve atölye öncesi model yeteneklerini tekrar doğrulayın.

## Yerel çıkarımı ayarlayın

[Foundry Local CLI referansını](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) izleyin. Windows&apos;ta `winget install Microsoft.FoundryLocal` ile kurulum yapın ve ardından terminalinizi yeniden açın. macOS Apple Silicon&apos;da önce `brew tap microsoft/foundrylocal`, sonra `brew install foundrylocal` kullanın.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternatif olarak, `foundry run phi-4-mini` etkileşimli bir sohbet indirir ve başlatır. Mevcut CLI sunucu çıkarımı için `foundry model load` kullanır; `foundry model run` komutu yoktur. Alias&apos;ı OpenAI SDK&apos;ye iletmek yerine genel API URL&apos;sini ve sürüm son eki dahil tam yüklenen model kimliğini kopyalayın.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Uç nokta döngüsel HTTP olmalıdır. Yerel istekler sahte bir SDK anahtarı kullanır ve bulut kimlik bilgilerini asla göndermez veya sessizce buluta geri dönmez. Yerel model çıkarımı için Azure aboneliği gerekmez.

`/image` veya bir görüntü not defteri için önce `foundry model info qwen3.5-9b`&apos;yi inceleyin. Katalog görsel desteği bildiriyorsa ve donanımınız bunu yükleyebiliyorsa, `foundry model load qwen3.5-9b` çalıştırın ve `FOUNDRY_LOCAL_VISION_MODEL`&apos;ü tam yüklü kimliği ile ayarlayın. Bu değişken olmadan, görüntü istekleri yapılandırma hatasıyla başarısız olur. Yalnızca metin Phi modeli görüntü anlamanın yerine geçmez.

### Donanım

Desteklenen Windows x64/Arm64 veya macOS Apple Silicon cihaz kullanın. Uyumlu bir CPU varyantı özel GPU veya NPU gerektirmez; bkz. [Foundry Local önkoşulları](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Bu atölye için **16 GB sistem RAM&apos;i** ve seçilen model ile çalışma zamanı için yeterli boş disk alanı planlayın. Bu bir örnek öneri olup üretici tarafından onaylı minimum değildir. İncelenen katalog, Phi-4-mini CPU indiriminin yaklaşık 4,8 GB ve Qwen3.5-9B CUDA indiriminin yaklaşık 7 GB olduğunu listeler. Daha küçük bir sadece metin duman testi için, `qwen2.5-0.5b-instruct-generic-cpu:4` varyantı yaklaşık 822 MB&apos;dir ve GPU sürücü bağımlılıklarından kaçınır; Phi veya akıl yürütme kalite eşdeğeri değildir. İndirme boyutu tepe RAM veya VRAM değildir; bağlam uzunluğu, görüntü girdileri ve yürütme sağlayıcısı ek yük getirir. Resmi sayfalarda evrensel bir model başına minimum belirtilmez; `foundry model info <alias>` inceleyip hedef donanımda yüklemeyi doğrulayın.

Doğrulama makinesinde Qwen3.5-9B CUDA varyantı yüklendi ancak çıkarım cuDNN Flash Attention hatasıyla başarısız oldu. Daha küçük, yaklaşık 1 GB&apos;lık bir `qwen3.5-0.8b-generic-cpu:3` alternatifi metin döndürdü ancak hem satır içi görüntü verisi hem de uzantının image-URL isteği ile hiçbir görüntü sağlanmadığını belirtti. Hiçbir görsel yol, kurulu Foundry Local çalışma zamanında çalışmadı. Görsel geçiş için hedef çalışma zamanında yerel görsel anlayışı doğrulayana kadar doğrulanmış görüntü destekli bulut dağıtımı kullanın. Başarılı model yükleme veya HTTP 200 yanıtı görüntü anlayışının kanıtı değildir.

## Python not defterlerini çalıştırın

Depo kökünden, Python 3.12 veya sonraki sürümde bir sanal ortam oluşturun ve ardından pinlenmiş çıkarım bağımlılıklarını yükleyin:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS veya Linux&apos;ta `source .venv/bin/activate` ile etkinleştirin. Not defteri sunucusunu başlatmadan önce sağlayıcı değişkenleri ayarlayın. Not defterini bu kontrolünden açın ve bu ortamın çekirdeğini seçin. Her taşınan not defteri, bulunduğu çalışma dizininden [foundry_client.py](../../../code/foundry_client.py)&apos;yi bulur; dizin kontrolün içinde olmalıdır. Hücreleri sırayla çalıştırın. Ek pinlenmiş paketler, not defterinin kurulum hücresinde gerektiği yerde yüklenir.

Oluşturulan kodu çalıştırmadan önce, özellikle görsel gösterimin `exec` hücresini inceleyin. Bu hücre sandbox&apos;lanmamıştır.

Depo kökünden çevrimdışı fabrika ve RAG regresyon kontrollerini çalıştırmak için:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Bu kontroller bulut çıkarımı ve arama için taklitler kullanır. Canlı bir dağıtım veya dizin geçişinin yerini tutmazlar.

## Codespaces ve sürekli entegrasyon

Depo devcontainer&apos;ı Python sağlar, ancak tüm eklenti geliştirme araçlarını değil. TypeScript örneği için geliştirme ortamında önce Node.js 22 LTS ve Azure CLI&apos;yi yükleyin. Codespaces içinde `az login` ile oturum açın ve aynı gizli olmayan uç nokta ve dağıtım değişkenlerini yapılandırın. Bulut çıkarımı Azure ücretlerine tabi olup Codespaces ücretsiz model çıkarımı sağlamaz.

Foundry Local, eklenti veya not defteri çekirdeğine ev sahipliği yapan makinede çalışır, tarayıcınızın bilgisayarında değil. Codespace&apos;in `localhost`&apos;sini dizüstü bilgisayarınızda çalışan bir modele yönlendirmeyin. Cihaz üzerindeki yol için desteklenen yerel işletim sistemini kullanın.

Hiçbir örnek iş akışı model anahtarı gerektirmez. Gözetimsiz bulut testleri için uygun RBAC ve ortam yapılandırması ile federasyonlu iş yükü kimliği kullanın; kişisel erişim belirteci eklemeyin. Çevrimdışı testleri ücretlendirilen canlı testlerden ayrı tutun.

## Resmi API referansları

| Öğe | Referans kontrol edildi |
|---|---|
| OpenAI SDK geçişi, Python ve JavaScript paketleri | [Geçiş kılavuzu](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Uç nokta, sürümlendirme, belirteç kapsamı ve RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi dağıtım adları ve resource-v1 tüketimi | [Azure CLI veya Bicep ile modelleri dağıtma](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Mevcut bulut teklif yaşam döngüsü | [Model emeklilik takvimi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` ve JavaScript istemcisi | [Desteklenen diller](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` kurulumu, model yükleme, kimlikler ve yerel API | [CLI referansı](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python istemci fabrikası ve odaklanmış kontroller | [Uygulama](../../../code/foundry_client.py), [testler](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->