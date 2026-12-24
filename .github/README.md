# Path of Building (PoE2) — Türkçe Arayüz (gayriresmî fork)

[Path of Building Community (PoE2)](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) için arayüzü Türkçeleştiren **gayriresmî** bir fork. Orijinal projeyle bağlantılı değildir ve onlar tarafından onaylanmamıştır. Hesaplama motoru ve oyun verisi orijinaliyle aynıdır; yalnızca ekrandaki metinler ve yardım açıklamaları eklenmiştir.

> Bu fork şu an orijinalin **0.27.0** sürümüne ve sonrasındaki 1.0.1 yama güncellemelerine (upstream `dev`, 24 Aralık 2026) dayanıyor.

## İndirme ve çalıştırma

1. [Releases](../../releases) sayfasından en son `PoB2-TR-….zip` dosyasını indir.
2. ZIP'i bir klasöre çıkar (ör. `C:\PoB2-TR`). İçinden çalıştırma, önce çıkar.
3. **`Baslat.bat`** dosyasına çift tıkla. (İstersen `runtime` klasöründeki `Path{space}of{space}Building-PoE2.exe` dosyasını doğrudan da çalıştırabilirsin; dosya adındaki `{space}` gerçek addır.)

Windows "tanınmayan uygulama" uyarısı verebilir; `.exe` imzasız. "Daha fazla bilgi → Yine de çalıştır" diyebilirsin. Çalıştırılan `.exe` orijinal projeninkiyle aynıdır.

### Bilmen gerekenler

- **Program kaynak klasöründen çalışır** (resmî kurulumdan farklı olarak), bu yüzden güncelleme denetimi kapalıdır. Böylece orijinal projenin güncellemesi Türkçe dosyaların üzerine yazmaz. Bunu belirten "Dev Mode" yazısı bu fork'ta gizlenmiştir.
- **Otomatik güncelleme yoktur.** Yeni sürüm için yeni ZIP'i indirmelisin.
- **Build'ler çıkışta sormadan yeniden kaydedilmez**, resmî sürümdeki gibi. (Normalde kaynak klasör kipinde bulunan sessiz otomatik kayıt bu fork'ta varsayılan olarak kapalıdır; Ayarlar'dan açılabilir.)
- **Build'lerin ve ayarların** ZIP'i açtığın klasördeki `src` içine yazılır (`src\Builds`, `src\Settings.xml`). Yeni sürüme geçerken önce bunları yedekle ve yeni klasöre kopyala.
- **Karakter içe aktarma** (Path of Exile ile giriş) orijinal projenin ayarlarını kullanır. Bu fork'ta o kısma dokunulmadı. Resmî bir ürün olmadığını unutma.

## Neler Türkçe?

- Ana ekran, Ayarlar, Import/Export, Pasif Ağaç sekmesi, Yapılandırma, Skills ve Items sekmeleri, açılır pencereler ve uyarılar.
- **Pasif ağaç tooltip'lerinde** her mod satırının altında soluk renkle Türkçesi görünür. "Bu node'u allocate etmek size şunu verir" gibi etki başlıkları da Türkçedir.
- **Calcs sekmesinde** bir bölüm başlığının veya satır etiketinin üzerine gelince ne anlama geldiğini açıklayan Türkçe bir tooltip çıkar. Soldaki yan paneldeki istatistiklerde de aynı şekilde.

### Bilerek İngilizce bırakılanlar

Oyun terimleri (skill, item, modifier ve stat adları; `allocate`, `Life`, `Energy Shield`, `Crit` gibi) çevrilmedi, çünkü hesaplayıcı bu metinleri ayrıştırır ve oyundaki adlarla bağını korumak istedik. Item tooltip'leri, Calcs'taki stat adları ve "About" penceresi de İngilizce kaldı.

## Bilinen sınırlar

- **Türkçe harfler ASCII'ye çevrilerek gösterilir** (`ç→c`, `ğ→g`, `ı→i`, `ö→o`, `ş→s`, `ü→u`). Programın yazı tipi yalnızca 128 ASCII karakter içeriyor; yazı tipi tablolarını genişletmeyi denedik, motor bunları okumuyor. Sözlükler gerçek Türkçe karakterlerle yazılıdır, motor Unicode öğrenirse ayrıca çeviri yapmaya gerek kalmaz.
- **Çeviriler yapay zekâ ile üretildi ve tek tek doğrulanmadı.** Pasif ağaç mod satırları makine çevirisidir. Calcs ve yan panel açıklamaları etiketlerden ve hesap kodundan türetildi, **oyun mekaniklerine göre doğrulanmadı**. Önemli bir kararı yalnızca bu açıklamalara göre verme. Yanlış gördüğün yeri bildirmeni rica ederiz.
- Orijinal metinler değiştiğinde ilgili satırın çevirisi **sessizce İngilizceye döner**. Bu fork'u senkron tutmak için bir denetim betiği var (aşağıya bak).
- Dil seçeneği yoktur, çeviri her zaman açıktır.

## Hata veya yanlış çeviri bildirme

- **Yanlış ya da eksik çeviri:** bu fork'un [Issues](../../issues) sayfasına yaz. Hangi sekmede, hangi metin olduğunu ve ekran görüntüsünü ekle.
- **Hesaplama veya program hatası:** önce orijinal Path of Building'de de olup olmadığına bak. Orada da oluyorsa [orijinal projeye](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/issues) bildir. Bu fork hesaplamaları değiştirmez.

## Çeviriyi kendin düzeltmek

Çeviriler `src/Locales/` klasöründedir:

| Dosya | İçerik |
|---|---|
| `tr.lua` | Arayüz metinleri (butonlar, popup'lar, başlıklar) |
| `tr_config.lua` | Yapılandırma sekmesi seçenekleri |
| `tr_tree.lua` | Pasif ağaç mod satırları |
| `tr_help.lua` | Calcs sekmesi hover açıklamaları |
| `tr_help_side.lua` | Yan panel hover açıklamaları |
| `Locale.lua` | Çeviri katmanı |

Bir dosyayı düzenledikten sonra programda **F5**'e basınca yeniden yüklenir. Çeviri yalnızca **birebir eşleşen** metinlerde çalışır; anahtarı (soldaki İngilizce metin) olduğu gibi bırak, sağdaki Türkçeyi değiştir.

## Orijinal projeyle senkron

Orijinal proje güncellendikçe bu fork elle (ve bir kontrol betiğiyle) güncellenir. `tools/check_translations.py` betiği, orijinalde değişen veya eklenen metinleri bulup hangi çevirilerin eskidiğini raporlar.

## Lisans ve teşekkür

Path of Building Community, [MIT lisansı](../LICENSE.md) ile dağıtılır; bu fork da aynı lisansı korur. Asıl yazılım [Path of Building Community](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) katkıcılarına aittir. Bu fork yalnızca bir çeviri katmanı ve çeviri dosyaları ekler.
