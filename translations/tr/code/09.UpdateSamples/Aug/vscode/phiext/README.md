# Phi kodlama asistanı için Visual Studio Code

Metin veya grafik görüntüsünden kod üreten bir Copilot Chat katılımcısı oluşturun. Varsayılan sağlayıcı Microsoft Foundry Models'dir; isteğe bağlı cihaz içi sağlayıcı ise Microsoft Foundry Local'tür.

Bu örnek daha önce Temmuz 2026'da kullanımdan kaldırılan GitHub Models'i kullanıyordu.

## Ön Koşullar

Node.js 22 LTS, npm ve Visual Studio Code 1.102 veya daha yenisini GitHub Copilot Chat erişimi ile yükleyin. Sabitlenen SDK'lar Node.js 22 gerektirir, uzantı işleyicisinde dahil. `/help` komutu Copilot modeli kullanır; `/gen` ve `/image` komutları seçtiğiniz Foundry sağlayıcısını kullanır.

Bulut çıkarımı için Azure aboneliği, bir Foundry kaynağı ve projesi, uyumlu metin ve görme modeli dağıtımları, Azure CLI ve kaynak üzerinde **Cognitive Services OpenAI User** erişimine ihtiyacınız vardır. Dağıtım, RBAC, Entra ID kimlik doğrulaması, model eşlemeleri, yerel kurulum, donanım ve Codespaces için [paylaşılan Foundry kurulumu](../../../../README-foundry.md) takip edin.

## Yapılandırma ve çalıştırma

1. Bir terminalde, bu klasörü çekiminizden açın:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. `.env`'i kaynak uç noktası ve dağıtım adlarınızla düzenleyin. `MODEL_PROVIDER=foundry` ve `FOUNDRY_AUTH=entra`'e dokunmayın. Bu ortamda `az login` ile oturum açın. Hata ayıklayıcı `.env` öğesini okur; anahtarlar VS Code ayarlarında saklanmaz. v1 uç noktası tarihli API sürümü ayarı gerektirmez.
3. Bu klasörü VS Code'de açın. `npm run compile` çalıştırın, sonra **F5** tuşuna basarak Extension Development Host'yü başlatın.
4. Yeni pencerede Copilot Chat'i açın ve `@phicoding /help`, `@phicoding /gen Write a Python sorting function` ile `@phicoding /image https://YOUR-HOST/chart.png`'ü deneyin. Hassas olmayan örnek veriler içeren erişilebilir bir PNG veya JPG URL'si kullanın.

Sadece gerekli olduğunda anahtar kimlik doğrulaması için, yok sayılan `.env` dosyanızda açıkça `FOUNDRY_AUTH=api-key` ve `FOUNDRY_API_KEY` ayarlayın. Dosyayı asla göndermeyin.

## Foundry Local kullanımı

CLI'yi kurun ve [yerel kurulum](../../../../README-foundry.md#yerel-çıkarımı-ayarlayın)'da açıklandığı gibi katalogu inceleyin. `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` ve `foundry model list --loaded --verbose` komutlarını çalıştırın. `.env`'yı güncelleyin:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT` ve model kimliğini CLI çıktısıyla değiştirin, sonra Extension Development Host'yi yeniden başlatın. Phi-4-mini sadece metin içindir. `/image` için, `foundry model info` çıktısı görsel desteği onaylayan bir model yükleyin, örneğin mevcutsa `qwen3.5-9b` ve `FOUNDRY_LOCAL_VISION_MODEL` değerini tam yüklü kimliği olarak ayarlayın. Bu olmadan komut, görselleri metin modeline veya buluta göndermek yerine yapılandırmanın eksik olduğunu bildirir.

## Örneği kontrol edin

```powershell
npm run test:unit
npm run lint
npm run package
```

Birim testleri, fabrikayı ve tüm üç komut işleyicisini yerel HTTP uç noktası taklidi ve VS Code API taklidi ile test eder. Gerçek model çıkarımı veya gerçek Copilot oturumu kanıtı değildirler. Oluşturulan çıktıyı kontrol etmek için yukarıdaki üç komutu elle dağıtımlarınız ve yerel modelleriniz üzerinde çalıştırın. `/gen` ve `/image` kod döner; oluşturulan fonksiyonları çalıştırmazlar.

[EKRAN GÖRÜNTÜSÜ GEREKİR: Entra kimlik doğrulamalı Foundry yapılandırması ve /gen çıktısı.]

[EKRAN GÖRÜNTÜSÜ GEREKİR: Foundry Local görme modeli yapılandırması ve /image çıktısı.]

## Uygulama ve referanslar

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) komutları ve istemleri korur. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) sağlayıcı seçimi, kimlik bilgileri ve model adlarını merkezileştirir. Eski belirteç ayarları kaldırılmıştır.

[OpenAI SDK geçiş rehberine](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 kimlik doğrulama referansına](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Yerel CLI referansına](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ve [VS Code Chat API'sine](https://code.visualstudio.com/api/extension-guides/chat) bakın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->