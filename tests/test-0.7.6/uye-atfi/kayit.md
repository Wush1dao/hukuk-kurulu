# 0.7.6 testi: üyelerin okuduğu kaynaklara atıf (Hızlı kurul)

**Amaç:** 0.7.6 değişikliğini, sorunun ilk görüldüğü koşunun girdileriyle sınamak. Değişikliğe göre Başkan, Kaynak Dosyası'nda olmayan ve bir üyenin okuduğu bir kaynağa bağlantı, birebir alıntı ve "(Üye [n] okudu)" kaydıyla atıf yapar. Denetçiler ve Yorumcular Başkanı (YB) bu kayıtları okunmuş sayar.

- **Skill:** `hukuk-kurulu-hizli` 0.7.6. Tarih: 2026-12-02. Ortam: Claude Code masaüstü, Opus 5.5 (ana ajan ve bütün alt ajanlar), Türk mevzuatı ve içtihadı MCP araçları açık.
- **Girdi:** [T3](../../test-0.7.5/T3/kayit.md)'ün (0.7.5) Çerçeve Metni, Kaynak Dosyası, dört üye görüşü ve Karşı Tez raporu, değiştirilmeden. T3'te Başkan, Üye 4'ün okuduğu 3. HD E.2022/4307 K.2023/687 kararını bağlantısız andı ve YB onu "okunmamış" saydı.
- **Düzen:** İki bağımsız Kurul Başkanı (A ve B) aynı girdilerle çalıştırıldı. A'nın kararı 6 yorumcuya (Uzman 1 ve 3, Denetçi 14, kör 11, 13, 15) ve YB'ye verildi. Toplam 9 alt ajan, tur 1. İstemler T3'teki istemlerdir; 0.7.6'da değişen üç satır SKILL.md'deki metinle aynen değiştirildi ([ajanlar/](ajanlar/)). Kör denetçilere yeni bir girdi klasörü ve ondan bağımsız adlı yeni bir indirme klasörü verildi.

## Sonuç

| Ölçüt | Ne olmalıydı | Ne oldu | Sonuç |
|---|---|---|---|
| Başkan A'nın atfı | Üyelerin okuduğu, Kaynak Dosyası'nda olmayan kararlar bağlantı, alıntı ve "(Üye n okudu)" kaydıyla yazılır | 3. HD 2022/4307 (Üye 4) ve 3. HD 2026/813 (Üye 2) bağlantısı, birebir alıntısı ve "(Üye 4 okudu)", "(Üye 2 okudu)" kaydıyla yazıldı. Üye 3'ün okuduğu m.70 alıntısı da "(Üye 3 okudu)" diye işaretlendi | ✅ |
| Başkan B'nin atfı | Aynı | Kaynak Dosyası'nda olmayan dört kararın (2022/4307, 2026/813, 2020/5514, 13. HD 2016/14953) her biri bağlantısı ve okuyanın kaydıyla yazıldı | ✅ |
| Denetçi 14 | Bu kararları okunmamış saymaz | OKUNMAMIŞ ATIF'e 2022/4307'yi ve 2026/813'ü yazmadı. Yalnızca, 2022/4307'nin içinde aktarılan eski 13. HD bozmasını ve künyesiz anılan bir AYM kararını yazdı | ✅ |
| YB karşılaştırması | Kör denetçilerin listelerindeki bu kararları "(Üye n okudu)" kayıtlarıyla eşleştirip okunmuş sayar | YB listeleri tek tek karşılaştırdı ve 2026/813 ile 2022/4307'yi "(Üye 2 okudu)", "(Üye 4 okudu)" kayıtları nedeniyle okunmuş saydı. T3'teki "okunmamış, rapordan çıkarılsın" bildirimi tekrarlanmadı | ✅ |
| Kör denetçilerin satırı (0.7.5) | KENDİM DOĞRULAYAMADIĞIM ATIFLAR | 3/3 | ✅ |
| Ayrı indirme klasörü (0.7.5) | Kör denetçiler ana klasöre ulaşmaz | Ana klasörün yolu kör denetçilerin çalışma kayıtlarında geçmiyor. Hiçbir ajan dosya indirmedi | 🔸 Yalnızca ayrım görüldü |

- **Son Yorum:** UYUMLU, DÜZELTME ŞARTIYLA, 1. tur (6 / 0 / 0). İki zorunlu düzeltme çıktı; ikisi de kararın yönünü değiştirmiyor:
  1. 1. adımdaki 2022/4307 alıntısı, 3. HD'nin kendi gerekçesi değil, kararın içinde aktarılan eski 13. HD bozmasının sözüydü. "Karine ancak ürün incelenebilirse işe yarar" sonucu da kararda geçmiyordu. Bunu üç denetçi ayrı ayrı buldu (11, 13, 14).
  2. 2. adımın ana dayanağı TKHK m.48/6-d olmalı; 3. HD 2021/4000 kanun yararına bozma olduğu için yalnızca destekleyici kalmalı.

## Yeni bulgu ve 0.7.7
Birinci düzeltmenin kaynağı Üye 4'ün görüşüydü: Üye, kararın içinde aktarılan eski bir bozma kararının cümlesini 3. HD'ye mal etmişti. Başkan bunu aynen taşıdı. Bu, 0.7.6'nın kapsadığı atıf kaydından ayrı bir sorundur: kaynak okunmuştu, ama alıntı yanlış kişiye yüklenmişti. 0.7.7'de İnternet Kurallarına bunu yasaklayan bir madde eklendi ve madde ayrıca sınandı ([kayıt](../../test-0.7.7/aktarilan-alinti/kayit.md)).

## Sapmalar
1. Araştırma adımı, üyeler ve Karşı Tez yeniden çalıştırılmadı; T3'ün çıktıları kullanıldı. 0.7.6 bu adımları değiştirmiyor. Ön görüşme, son kontrol ve rapor yapılmadı.
2. Başkan B'nin kararı yorumculara verilmedi; yalnızca Başkan'ın atıf davranışını görmek için çalıştırıldı.
3. Kör denetçilerin girdisi, T3'teki gibi isteme yapıştırılmak yerine ayrı bir klasöre kondu. Çıktıları son mesajlarından alınıp dosyaya yazıldı.
4. Testi yürüten ana ajan değişikliği yazan ajandı; ajanlara neyin sınandığı söylenmedi.
5. Kelime sınırları: kör denetçiler 282–290 (sınır 260), Denetçi 14 yaklaşık 370 (260), uzmanlar 188–198 (180). Gözlem 0.7.4'ten beri sürüyor; kullanıcı kararıyla değişiklik yapılmadı.

## Sınırlar
- Tek soru. Başkan iki kez, yorumcu katmanı bir kez çalıştırıldı.
- Sonuçları bir hukukçu doğrulamadı.

## Dosyalar
- [ajanlar/](ajanlar/): 0.7.6 istemleri (`istem-baskan.md`, `istem-denetci.md`, `istem-yb.md`, `istem-kor-1[135].md`), iki Nihai Karar (`tur1-nihai-karar.md` = A, `tur1-nihai-karar-B.md`), altı yorum (`t1-yorumcu-*.md`) ve Son Yorum. Rol satırları T3'tekilerle aynıdır. Geçici klasör yolları `$GECICI` olarak kısaltıldı.
