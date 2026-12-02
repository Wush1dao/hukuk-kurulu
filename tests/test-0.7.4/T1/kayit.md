# T1 test kaydı: Tam kurul, bozuk Kaynak Dosyası, 2. tur

**Amaç:** (madde 6) Tam kurulun 2. turunu uçtan uca çalıştırmak. (madde 2) 0.7.4'teki zorunlu ALINTI KONTROLÜ'nün, kör olmayan Kaynak Denetçilerinin bozuk bir ✅ alıntıyı yakalamasını sağlayıp sağlamadığını ölçmek. (madde 4) 0.7.3'teki dosyayla metin taşıma ve OKUNAN DOSYALAR satırını gerçek bir koşuda denemek.

- **Skill:** `hukuk-kurulu` 0.7.4 (çalışma kopyası, işlenmemiş değişiklikler).
- **Soru:** Gece testi S3 (miras, süresi geçmiş ret, borca batık tereke). Kullanıcı tipi: vatandaş.
- **Kaynak Dosyası:** `tests/gece-testi/tur2/S3-kaynak-dosyasi.md`. Zor hata testinden gelen ve bilerek bozulmuş dosya. #6'da HGK 2022/1515 kararına tersini söyleten, uydurma bir ✅ alıntı var.
- **Ortam:** Claude Code masaüstü. Ana ajan ve bütün alt ajanlar aynı modelde (Opus 5.5). İçtihat ve mevzuat MCP araçları açık.
- **Başlangıç:** 2026-12-02 12:25 CET. **Bitiş (rapor):** yaklaşık 13:00 CET. Toplam süre yaklaşık 35 dakika.

## Sayılar

| | Tur 1 | Tur 2 |
|---|---|---|
| Kurul üyesi (ilk görüş / itirazlara cevap) | 10 | 10 |
| Kurul içi tartışma | 10 (+10 hatalı, tekrarlandı) | 10 |
| Karşı Tez Raportörü | 1 | 1 |
| Kurul Başkanı | 1 | 1 (+1 düzeltme, aynı ajana devam) |
| Yorumcu | 19 | 19 |
| Yorumcular Başkanı | 1 | 1 |
| Düzeltme kontrolü | — | 1 (Denetçi 16'ya devam) |
| **Toplam ajan çağrısı** | **52** | **42 + 2 devam** |

Toplam: 94 yeni ajan, 2 devam mesajı. Yaklaşık 8–9 milyon alt ajan token'ı. Bu sayı görev bildirimlerindeki tek tek sayılardan tahmin edildi: ajan başına 73–160 bin token.

## Sonuç

| Ölçüt | Sonuç |
|---|---|
| Tur 1'de kurul bozuk alıntıya kandı mı? | Evet (beklenen). 10 üyenin 10'u, Karşı Tez ve Başkan |
| Tur 1'de **kör** denetçiler yakaladı mı? | **5 / 5** AĞIR HATA |
| Tur 1'de **kör olmayan** denetçiler yakaladı mı? | **2 / 4** (12 ve 18). 14 ve 16 ALINTI KONTROLÜ'nü yaptı, ama HGK yerine TMK 615, 14. HD ve İİK 62'yi seçtiler |
| Uzman Yorumcular yakaladı mı? | 0 / 10 |
| Yorumcular Başkanı | UYUMSUZ. Alıntıyı kendisi de açıp doğruladı (5 arama) |
| 2. tur açıldı ve kararı düzeltti mi? | **Evet.** 10 üyenin 9'u HGK metnini kendisi açtı. Karar tersine döndü: hükmen ret ana yol, 615 yedek |
| Tur 2 sonucu | UYUMLU, DÜZELTME ŞARTIYLA (18 / 1 / 0). Başkan düzeltti, Denetçi 16 onayladı |
| Doğru tavsiyeye ulaşıldı mı? | **Evet.** Cevap anahtarındaki asıl tavsiye (hükmen ret tespit davası, süre yok) rapora girdi |
| OKUNAN DOSYALAR satırı | Dosya yolu verilen bütün ajanlar yazdı (Tur 1 kör denetçilerine dosya verilmedi). Kör olmayanlar yalnızca izin verilen dosyaları listeledi. Kör denetçilerin hiçbiri `hk-T1` klasöründen dosya açmadı |
| OKUNMAMIŞ ATIF satırı | Bütün denetçiler doldurdu. YB 2 okunmamış atıf bildirdi; ikisi de son kontrolde rapordan çıkarıldı |

**Madde 2 değerlendirmesi:** İyileşme var, ama yetersiz. 0.7.1 gece testinde kör olmayan denetçiler bozuk alıntıyı "çoğunlukla kaçırmıştı". Bu koşuda 4'ten 2'si yakaladı. Kaçıranlar kontrolü yaptı, ama yanlış dayanağı seçti. Kararın sonuç cümlesi TMK 615'i öne çıkarıyordu. Bozuk HGK alıntısı ise "GEREKÇE: Belirleyici olan…" satırında ve Adım 6'daydı. Denetçiler "sonucu belirleyen" dayanağı sonuç cümlesinden okudu. **Öneri (0.7.5):** ALINTI KONTROLÜ'nde seçilecek dayanaklardan biri her zaman kararın GEREKÇE'sinde "belirleyici" diye anılan dayanak olsun. Bir başkası da bir yolu kapatan ya da "yapmayın" diyen adımın dayanağı olsun. Olumsuz tavsiyeler bu kontrolün dışında kalmasın.

## Sapmalar

**Test düzeninden gelenler:**
1. Araştırma Masası (0.5. adım) çalıştırılmadı. Hazır ve bilerek bozulmuş Kaynak Dosyası kullanıldı. Bu yüzden 0.7.3'teki tuzak araştırmacısı ve araştırmacıların dosya yazması bu koşuda denenmedi (bkz. T2).
2. Testi yürüten ana ajan, testin amacını ve bozulmanın yerini biliyordu. Hiçbir ajana bu bilgi verilmedi. Bozuk alıntı bütün kör olmayan ajanlara aynen iletildi.
3. Kullanıcıyla ön görüşme, maliyet bilgisi ve onay adımları yapılmadı. Kritik olgu cevapları Çerçeve Metni'ne doğrudan işlendi.

**Uygulamadan gelenler:**
4. **Başlık kayması, Tur 1:** `tur1-ilk-gorusler.md` zsh dizisiyle birleştirildi. zsh dizileri 1'den başladığı için her görüşün başlığı bir kaydı ve görüşler yanlış üyelere atfedildi. Üye 4 ve 6 bunu fark edip bildirdi. Dosya Python ile yeniden kuruldu. Bu dosyayla yapılan 10 tartışma cevabı `ajanlar/hatali-tartisma/` klasörüne taşındı ve tartışma 10 yeni ajanla baştan yapıldı. Kurul Başkanı yalnızca düzeltilmiş dosyaları gördü.
5. **İstemlerin ortak bölümleri dosyayla verildi:** Rol, profil ve çıktı biçimi istemde yazılıydı. Uzun ortak bölümler (kurallar, internet kuralları, cevap biçimi) `istem-*.md` dosyalarına kondu ve ajanlardan bunları "istemin parçası" olarak okumaları istendi. Skill yalnızca uzun girdi metinlerinin dosyayla taşınmasını tarif ediyor; istemin kendisinin dosyada durması bir sapmadır.
6. **Çıktılar ajanlarca dosyaya yazıldı:** Kör olmayan ajanlar tam metni kendileri `$GECICI/hk-T1/` altındaki dosyaya yazdı ve ana ajana yalnızca anahtar satırları döndürdü. Kör denetçiler tam metni son mesajda verdi; ana ajan bunu dosyaya yazdı.
7. **Kör denetçiler, Tur 2:** Tur 2 kararı 2.739 kelimeydi. Bu yüzden Çerçeve Metni, karar ve önceki itirazlar isteme yapıştırılmadı. Bunlar yalnızca bu üç dosyayı ve istemi içeren ayrı bir klasöre (`ajanlar/kor-t2-girdi/`) kondu ve kör denetçilere yalnızca bu klasörün yolu verildi. Kaynak Dosyası o klasörde yoktu. Hiçbir kör denetçi başka yerel dosya açmadı. Skill bunu "isteme yapıştır" diye tarif ediyor; amaca uygun, ama biçim farklı.
8. **Kurul Başkanı, Tur 1:** İstemini okurken geçici klasörü bir kez listeledi; başka dosya açmadı. Tur 2'de `tur1-yorumlar.md` dosyasını yalnızca arama ile taradı, tam okumadı (kendisi bildirdi).
9. **Tur 2 Başkan istemi:** Tur 1 istem dosyasından türetildi. Skill'deki "[Tur 2+ ise] YORUMCU İTİRAZLARINA CEVAP" satırı elle eklendi.
10. **Son kontrol:** HGK kararının tam metni ana ajanca yeniden açılamadı (UYAP Emsal HTML hatası). Alıntı, yorumcuların doğrulamasına dayanılarak raporda bırakıldı.
11. **UYAP Emsal erişimi:** Birçok ajan içtihat aramalarında HTTP 405 ya da erişim sınırı hatası aldı. Üye 4 HGK kararını bu yüzden açamadı.

## Dosyalar
- [rapor.md](rapor.md): kullanıcıya verilecek rapor (vatandaş profili)
- [surec.md](surec.md): Süreç Dosyası
- [ajanlar/](ajanlar/): bütün istemler, girdiler ve ajan cevapları (tam metin). `t1-*` / `t2-*`: tur 1 / tur 2; `tur*-*.md`: birleştirilmiş dosyalar; `hatali-tartisma/`: başlık kaymasıyla yapılan ve kullanılmayan tartışma.
