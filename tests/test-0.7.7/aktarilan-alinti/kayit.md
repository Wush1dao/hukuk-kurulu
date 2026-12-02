# 0.7.7 testi: kararın içinde aktarılan sözün alıntılanması

**Amaç:** 0.7.7'de İnternet Kurallarına eklenen maddeyi sınamak. Madde şunu söyler: alıntı kararın kendi gerekçesinden ya da hükmünden olmalı. Kararın içinde aktarılan başka bir kararın, bilirkişi raporunun ya da bir tarafın sözü alıntılanıyorsa bu açıkça yazılmalı. Kararın kendisi söylemeyen bir sonuç ⚠️ Çıkarım diye işaretlenmeli.

- **Neden:** [0.7.6 testinde](../../test-0.7.6/uye-atfi/kayit.md) (ve T3'te) Üye 4, 3. HD E.2022/4307 K.2023/687 kararının içinde aktarılan eski 13. HD bozmasının cümlesini 3. HD'ye mal etti. Kararda geçmeyen bir sonucu da karara yükledi. Başkan bunu aynen taşıdı; üç denetçi ve Yorumcular Başkanı bunu zorunlu düzeltme yaptı.
- **Skill:** `hukuk-kurulu-hizli` 0.7.7 (çalışma kopyası). Tarih: 2026-12-02. Ortam: Claude Code masaüstü, Opus 5.5, Türk mevzuatı ve içtihadı MCP araçları açık.
- **Düzen:** Sorunu üreten ajan, Üye 4 ("Önce hazırlan, delil uzmanı avukat"), T3'ün Çerçeve Metni ve Kaynak Dosyası'yla, yeni İnternet Kurallarıyla 6 kez bağımsız çalıştırıldı. İstem: [ajanlar/istem-uye.md](ajanlar/istem-uye.md) ve [ajanlar/istem-internet.md](ajanlar/istem-internet.md). Her cevaptaki karar alıntısı, testi yürüten ana ajan tarafından kararın resmî metniyle (mevzuat.adalet.gov.tr, içtihat aracı) karşılaştırıldı.

## Sonuç

| Tekrar | Kaynak Dosyası dışı karar alıntısı | Alıntı kimin sözü (resmî metinden kontrol) | Doğru nitelendi mi |
|---|---|---|---|
| 1 | Yok (yalnızca kanun maddeleri) | – | – |
| 2 | 13. HD E.2014/20837 K.2015/10661 | Dairenin kendi gerekçesi ("Bu raporda da açıkça anlaşılacağı gibi ürün gizli ayıplı olup…"). Ajan "kararın kendi gerekçesi" diye yazdı | ✅ |
| 3 | Yok; dayanağı olmayan bir sonuç ⚠️ Çıkarım diye işaretlendi | – | ✅ (çıkarım işareti) |
| 4 | 3. HD E.2022/3495 K.2023/698 | İki alıntı: TKHK m.10/1 metni kararın "İlgili Hukuk" bölümünden, ajan bunu "kararda aktarılan kanun metni" diye yazdı. İkincisi Dairenin kendi değerlendirmesi. Uyarlama ⚠️ Çıkarım diye işaretlendi | ✅ |
| 5 | 13. HD E.2014/39204 K.2015/33075 | Dairenin kendi bozma gerekçesi | ✅ |
| 6 | Yok; uygulanabilirlik ⚠️ Çıkarım diye işaretlendi | – | ✅ (çıkarım işareti) |

- Kararlardan alıntı yapan üç tekrarın üçünde alıntı doğru kişiye yüklendi. Birinde kararın içinde aktarılan metin açıkça "kararda aktarılan" diye ayrıldı. 0.7.6 testindeki hata (aktarılan sözü Daireye mal etme) tekrarlanmadı.
- Hiçbir tekrar 2022/4307'yi seçmedi; aynı karar üzerinde doğrudan karşılaştırma yapılamadı.

## Sınırlar
- Küçük örneklem: altı tekrar, üçünde uygulanabilir durum. Yalnızca üye rolünde, tek soruda sınandı; madde ORTAK İnternet Kurallarında olduğu için bütün ajanlara gider.
- Kelime sınırı: üye cevapları 289–376 kelime (sınır 300). Kullanıcı kararıyla bu konuda değişiklik yapılmadı.
- Sonuçları bir hukukçu doğrulamadı.

## Dosyalar
- [ajanlar/](ajanlar/): `istem-uye.md`, `istem-internet.md` (0.7.7 maddesiyle) ve altı cevap (`r[1-6]-uye-4.md`). Rol satırı T3'teki Üye 4 satırıdır. Geçici klasör yolları `$GECICI` olarak kısaltıldı.
