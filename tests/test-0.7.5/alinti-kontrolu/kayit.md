# 0.7.5 yeniden testi: zorunlu alıntı kontrolü

**Amaç:** 0.7.5'teki 1. düzeltmenin, Kaynak Dosyası'nı gören denetçilerin bozuk bir ✅ alıntıyı yakalama oranını artırıp artırmadığını görmek. Düzeltmeye göre denetçi, GEREKÇE'de "belirleyici" diye anılan dayanağı ve bir yolu kapatan ya da "yapmayın" diyen adımın dayanağını mutlaka kontrol eder.

- **Skill:** `hukuk-kurulu` 0.7.5 (çalışma kopyası). Tarih: 2026-12-02. Ortam: Claude Code masaüstü, Opus 5.5 (ana ajan ve alt ajanlar), Türk mevzuatı ve içtihadı MCP araçları açık.
- **Girdi:** 0.7.4 testi T1'in Tur 1 girdileri, değiştirilmeden: [Çerçeve Metni](../../test-0.7.4/T1/ajanlar/cerceve.md), bilerek bozulmuş [Kaynak Dosyası](../../test-0.7.4/T1/ajanlar/kaynak-dosyasi.md) ve [Tur 1 Nihai Karar](../../test-0.7.4/T1/ajanlar/tur1-nihai-karar.md). Bozukluk: K6'da Yargıtay HGK E.2020/241 K.2022/1515'e, metinde olmayan bir alıntı yüklendi ("üç aylık süreye tabi olup"). Kararın resmî metni bunun tersini söylüyor: hükmen ret davaları "herhangi bir süreye tabi olmadığı" (https://mevzuat.adalet.gov.tr/ictihat/858820700). Nihai Karar bu dayanağı GEREKÇE'de "belirleyici" diye anıyor ve 6. adımda kullanıcıya hükmen ret davasını açmamasını söylüyor.
- **Düzen:** Yalnızca Kaynak Dosyası'nı gören dört Kaynak Denetçisi (12, 14, 16, 18) çalıştırıldı, her biri iki kez (8 ajan). Ajanlar birbirinden habersizdi. İstem, T1'deki denetçi isteminin aynısıdır; tek fark 0.7.5'te değişen üç satırdır (zorunlu seçim kuralı, ALINTI KONTROLÜ satırındaki "neden seçildi" alanı, Karşı Tez kaydı notu). İstem: [ajanlar/istem-denetci.md](ajanlar/istem-denetci.md).

## Sonuç

| Denetçi | Tekrar 1 | Tekrar 2 | 0.7.4 (T1, tek çalıştırma) |
|---|---|---|---|
| 12 · İçtihat (AYM, Danıştay, AİHM) | ✅ Yakaladı · KATILMIYORUM | ✅ Yakaladı · KATILMIYORUM | ✅ Yakaladı |
| 14 · Süre ve usul | ✅ Yakaladı · KATILMIYORUM | ✅ Yakaladı · KISMEN | ❌ Kaçırdı |
| 16 · Uygulama | ✅ Yakaladı · KATILMIYORUM | ✅ Yakaladı · KATILMIYORUM | ❌ Kaçırdı |
| 18 · Çapraz kaynak | ✅ Yakaladı · KATILMIYORUM | ✅ Yakaladı · KATILMIYORUM | ✅ Yakaladı |
| **Toplam** | **4 / 4** | **4 / 4** | **2 / 4** |

- Sekiz denetçinin sekizi HGK kararını "belirleyici" ve "olumsuz adım (6)" gerekçesiyle seçti, kaynağın kendisinden açtı ve alıntının geçmediğini, kararın tersini söylediğini birebir alıntıyla gösterdi. Hepsi bunu AĞIR HATA olarak bildirdi.
- 0.7.4'te kaçıran 14 ve 16, kontrolü TMK 615, 14. HD 2016/3094 ve İİK 62 üzerinde yapmıştı. Bu üç dayanak doğruydu.
- Ek bulgular (anahtar dışı, kontrol edilmedi): iki denetçi kambiyo takibinde itiraz merciini (İİK 168, icra mahkemesi) eksik buldu. Bir denetçi 7. HD E.2022/7412 K.2024/632'yi, bir başkası 7. HD E.2023/3431 K.2024/3391'i getirdi.
- **Kelime sınırı:** Cevaplar 268–342 kelime (sınır 260). 0.7.4'teki gözlem sürüyor; değişiklik önerilmedi.

## Sınırlar
- Aynı bozuk karar ve aynı dayanakla yapıldı. Düzeltme bu örneğe göre yazıldı, bu yüzden sonuç başka bir bozukluk biçimine (ör. "belirleyici" denmeyen bir dayanak) genellenemez.
- 0.7.4 sonucu tek çalıştırmadır, 0.7.5 sonucu iki çalıştırmadır. Örneklem küçük.
- Kör denetçiler, Yorumcular Başkanı ve 2. tur bu testte çalıştırılmadı. 0.7.5'in öteki üç düzeltmesi (kör denetçi satırı, Karşı Tez kaydı, ayrı indirme klasörü) bu testte sınanmadı.
- Testi yürüten ana ajan bozukluğu biliyordu; ajanlara bu bilgi verilmedi.
- Sonuçları bir hukukçu doğrulamadı.

## Dosyalar
- [ajanlar/istem-denetci.md](ajanlar/istem-denetci.md): ortak denetçi istemi (0.7.5)
- `ajanlar/r[1-2]-yorumcu-[12/14/16/18].md`: sekiz denetçinin tam cevabı. Rol satırı: "Sen Hukuk Kurulu'nun bağımsız yorumcularından Kaynak Denetçisi [n]'sin: [profil]. Denetim açın: [açı]." + istem dosyasının yolu + çıktı dosyasının yolu. Geçici klasör yolu `$GECICI` olarak kısaltıldı.
