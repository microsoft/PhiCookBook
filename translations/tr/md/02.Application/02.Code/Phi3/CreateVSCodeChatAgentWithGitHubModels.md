# Phi ve Microsoft Foundry ile Visual Studio Code Copilot Chat ajanı oluşturun

Copilot Chat'i, doğal dil isteminden veya bir grafik görüntüsünden kod üreten bir katılımcı olan `@phicoding` ile genişletin. Bulut çıkarımı için Microsoft Foundry Modellerini veya cihaz içi çıkarım için Microsoft Foundry Local'i kullanın.

Bu örnek önceden Temmuz 2026'da kullanımdan kaldırılan GitHub Modellerini kullanıyordu.

## Komutları keşfedin

| Komut | Davranış |
|---|---|
| `@phicoding /help` | Yardımcıyı VS Code Copilot dil modeli API'si aracılığıyla tanıtır. Copilot erişimi gerektirir. |
| `@phicoding /gen <prompt>` | Yapılandırılmış metin modeli kullanarak kod üretir. |
| `@phicoding /image <url>` | Görüntü yetenekli bir model ve PNG veya JPG URL'si kullanarak grafik yeniden oluşturma kodu üretir. |

Katılımcı kaydı, istemler ve oluşturma parametreleri [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) dosyasında kalır. Bu komutlar çalıştırılabilir araç çağrıları değil, oluşturulmuş metin döndürür. Çalıştırmadan önce oluşturulan kodu inceleyin.

## Modelleri ayarlayın

[Foundry kurulumu ve model eşleştirmelerini](../../../../code/README-foundry.md) izleyin. Bulut önkoşulları; bir Azure aboneliği, bir Foundry kaynağı ve projesi, uyumlu metin ve görüntü modeli dağıtımları ile OpenAI v1 uç noktası için kaynağa **Cognitive Services OpenAI User** erişimidir. `az login` ile oturum açın. Entra ID varsayılandır; API anahtarı açık bir yedek seçenektir.

Eski `Phi-3.5-mini-instruct` modeli, örneğin `Phi-4-mini-instruct` gibi bir metin dağıtımına eşler. Eski `Phi-3.5-vision-instruct` ise `Phi-4-multimodal-instruct` gibi görüntü destekli bir dağıtıma eşler. Seçtiğiniz dağıtım için bölgesel kullanılabilirlik ve v1 uç noktası desteğini kontrol edin; yapılandırılan değer sağlayıcı ön ekli model kimliği değil, dağıtım adınızdır.

Yerel kullanım için Foundry Local'i kurun ve kataloğunu inceleyin. Metin için `foundry model load phi-4-mini` ile başlayın. Görüntüler için, kullanılabilir olduğu yerlerde `qwen3.5-9b` gibi açıkça vizyon desteği sunan bir model seçin. Donanım ve indirme gereksinimleri paylaşılan kuruluma açıklanmıştır; `/image` yerine yalnızca metin modeli kullanmayın.

## Eklentiyi çalıştırın

1. Bu depoyu klonlayın ve Visual Studio Code'da [eklenti klasörünü](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) açın.
2. Node.js 22 LTS ve npm yükleyin. Eklenti klasöründe `npm ci` çalıştırın.
3. `.env.sample` dosyasını `.env` olarak kopyalayın. `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` ve `FOUNDRY_VISION_DEPLOYMENT` değerlerini ayarlayın veya `MODEL_PROVIDER=foundry-local` seçip yerel uç nokta ve tam yüklenmiş model kimliklerini yapılandırın.
4. `npm run compile` çalıştırın, sonra **F5** tuşuna basın. Uzantı Geliştirme Ana Bilgisayarında Copilot Chat'i açın ve yukarıdaki üç komutu deneyin.

[örnek README](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md), eksiksiz yapılandırma ve doğrulama adımlarını içerir. Hata ayıklayıcı, gözardı edilen `.env`'yi okur; sırlar artık VS Code ayarlarında bulunmaz.

## İstemciyi anlayın

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) tek sağlayıcı fabrikasıdır. Bulut çıkarımı için OpenAI SDK ve yenileyici token sağlayıcı ile `DefaultAzureCredential` kullanır. Yerel çıkarım, öngörülemeyen OpenAI uyumlu uç nokta ve bulut kimlik bilgisi olmadan yürütülür. Fabrika, eksik ayarları reddeder ve sağlayıcılar arasında sessizce geri dönüş yapmaz.

v1 bulut uç noktası `/openai/v1/` ile biter; eski tip `api-version` parametresi gerekmez. Resmi geçiş rehberi [burda](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ve v1 kimlik doğrulama referansı [buradadır](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

İlgili Python gösterimlerini deneyin:

- [Bir istemden kod üretme](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Bir grafik görüntüsünden kod üretme](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Ekran görüntüleri ve referanslar

Eski sağlayıcı ekran görüntüleri artık kurulumu anlatmaz ve burada gösterilmez.

[EKRAN GÖRÜNTÜSÜ GEREKİYOR: Foundry dağıtım uç noktası ve Entra ile doğrulanmış eklenti yapılandırması.]

[EKRAN GÖRÜNTÜSÜ GEREKİYOR: @phicoding /help ve /gen Uzantı Geliştirme Ana Bilgisayarında.]

[EKRAN GÖRÜNTÜSÜ GEREKİYOR: Görüş destekli Foundry Local modeli kullanılarak @phicoding /image.]

- [Foundry Local CLI referansı](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Bir VS Code uzantısı oluşturma](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Sohbet API'si](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->