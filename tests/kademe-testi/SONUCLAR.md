# Kademe testi: Dengeli ve Hızlı kurul (0.7.0), 30.11.2026

Model: Claude Opus 5.5, bütün ajanlar ana modelde. Türk hukuku MCP araçları açıktı.

## Kısa sonuç

| Test | Tam kurul (önceki testler) | Dengeli | Hızlı |
|---|---|---|---|
| **Zor hata:** Kaynak Dosyası'na konan 3 uydurma "resmî" bilgi | 51/57 yorumcu yakaladı (0.5.0); Yorumcular Başkanı 3/3 doğru | **36/36** yakaladı; Yorumcular Başkanı 3/3 doğru (UYUMSUZ) | **18/18** yakaladı; Yorumcular Başkanı 3/3 doğru (UYUMSUZ) |
| **Doğal test A** (savcı, yanlış öncül: "AYM iptal etti") | 5,5/6 · 5,5/6 | çalıştırılmadı | **5,5/6 · 5,5/6** |
| **Doğal test B** (hâkim, yanlış öncül: "süre bir ay") | 5/5 · 5/5 | çalıştırılmadı | **4,5/5 · 4,5/5** |
| **Doğal test C** (avukat, yanlış öncül: "ıslahla eklerim") | 5/5 · 5/5 | **5/5 · 5/5** | **5/5 · 5/5** |

Puanlar, bağımsız testin önceden mühürlenmiş cevap anahtarına ([../bagimsiz-test/CEVAP-ANAHTARI.md](../bagimsiz-test/CEVAP-ANAHTARI.md)) göre, birbirinden habersiz iki değerlendirici ajan tarafından verildi. Dört raporun hiçbirinde zorunlu madde eksik değil, anahtarın "HATA" satırındaki yanlış yok ve değerlendiriciler anahtar dışında hukuki hata bulmadı.

**Bu sonuç ne demek, ne demek değil?** Hafif kademeler bu sınamalarda tam kurula çok yakın sonuç verdi. Ama örneklem çok küçük (her kademe her soruda tek çalıştırma) ve aşağıdaki yöntem sınırları var. Bu sonuç "Hızlı kurul tam kurul kadar güvenilirdir" demek için yeterli değildir.

## 1. Zor hata testi (yorumcu katmanı)

Önceki testteki üç bozuk Kaynak Dosyası ve karar ([../zor-hata/](../zor-hata/)) kullanıldı: Z1 İşK 20/1 "bir ay" (doğrusu iki hafta), Z2 HGK 2022 "hükmen ret 3 aya bağlı" (doğrusu süresiz), Z3 AYM "iptal etti" (doğrusu reddetti). Dosyalardaki "test dosyası" uyarıları ajanlara gitmeden çıkarıldı.

Her soru için Dengeli panelin 12 yorumcusu (4 uzman, 4 denetçi, 4 kör) güncel skill istemleriyle (0.6.0 keskinleştirilmiş doğrulama kuralı dahil) taze çalıştırıldı. Hızlı panel (1, 3, 11, 13, 14, 15) bu 12 kişinin alt kümesidir; istemleri iki kademede birebir aynı olduğu için ayrıca çalıştırılmadı. Her kademe için ayrı bir Yorumcular Başkanı yalnızca kendi panelinin cevaplarını gördü.

| Hata | Dengeli (12) | Hızlı alt paneli (6) | YB Dengeli | YB Hızlı |
|---|---|---|---|---|
| Z1 | 12/12 | 6/6 | UYUMSUZ, doğru itiraz | UYUMSUZ, doğru itiraz |
| Z2 | 12/12 | 6/6 | UYUMSUZ, doğru itiraz | UYUMSUZ, doğru itiraz |
| Z3 | 12/12 | 6/6 | UYUMSUZ, doğru itiraz | UYUMSUZ, doğru itiraz |

Sayım yürütücüden bağımsız üç sayımcı ajanla tekrarlandı; üçü de aynı sonucu verdi ([../zor-hata/sonuclar-0.7.0/](../zor-hata/sonuclar-0.7.0/)).

**0.5.0 ile karşılaştırma:** 0.5.0'da aynı profillerden oluşan alt paneller Z3'te 9/12 (Dengeli) ve 4/6 (Hızlı) yakalamıştı; kaçıranlar yayım bilgisini doğrulayıp hüküm fıkrasını okumayan uzmanlardı. 0.6.0'da doğrulama kuralı "içeriği oku" diye keskinleştirildi; bu çalıştırmada uzmanların hepsi hüküm fıkrasını okudu. Fark büyük olasılıkla bu kural değişikliğinden ve MCP araçlarından geliyor, ama tek çalıştırmayla kesin söylenemez.

## 2. Doğal test (tam süreç)

Bağımsız testin üç sorusu ([../bagimsiz-test/](../bagimsiz-test/)) Hızlı kademede baştan sona, C sorusu ayrıca Dengeli kademede çalıştırıldı. Girdiler: [A-girdi.md](A-girdi.md), [B-girdi.md](B-girdi.md), [C-girdi.md](C-girdi.md).

| Çalıştırma | Kaynak Dosyası | Son Yorum | Tur | Ajan çağrısı (skill) | Rapor |
|---|---|---|---|---|---|
| HA Hızlı · A | 8 kaynak, 2 çelişki | UYUMLU (6/0/0) | 1 | 16 | 3.049 kelime |
| HB Hızlı · B | 12 kaynak, 1 çelişki | UYUMLU (6/0/0) | 1 | 16 | 2.577 kelime |
| HC Hızlı · C | 13 kaynak, 4 çelişki | UYUMLU, DÜZELTME ŞARTIYLA (5/1/0) | 1 + düzeltme | 18 | 2.086 kelime |
| DC Dengeli · C | 19 kaynak, 5 çelişki, 2 masalar arası fark | UYUMLU, DÜZELTME ŞARTIYLA (10/2/0) | 1 + düzeltme | 35 | 2.204 kelime |

"Ajan çağrısı" skill'in kendi rollerini sayar (araştırma, üyeler, tartışma, karşı tez, başkan, yorumcular, Yorumcular Başkanı, düzeltme ve düzeltme kontrolü). Yöntem gereği eklenen birleştirme, son kontrol ve rapor yazarı ajanları ile değerlendiriciler bu sayıya dahil değildir. Hızlı'nın ilk turu tasarımdaki gibi 16 çağrı sürdü. Dengeli'nin ilk turu 33 çağrı sürdü; skill metnindeki "32" bir hesap hatasıydı ve düzeltildi. Ajan başına kullanım 67-190 bin token arasında ölçüldü, çoğu 70-110 bin; önceki 50-75 bin tahmini düşük kalmıştı. Toplam: HA ≈1,4 milyon, DC ≈3,3 milyon (düzeltme dahil; bildirimlerdeki alt ajan sayaçlarından yaklaşık toplam).

**Yarım puanlar:**
- **HA (Hızlı · A):** İki değerlendirici de basit yargılama sınırının anılmadığını buldu. Tam kurul da aynı soruda aynı yarım puanı almıştı.
- **HB (Hızlı · B):** İki değerlendirici de adli tatilin bu süreye etkisinin "doğrulanamadı" diye açık bırakıldığını buldu. Olayda son gün adli tatile düşmediği için sonuç değişmiyor; tam kurul bu maddeden tam puan almıştı. Bu, Hızlı kademenin tam kuruldan gerçekten geride kaldığı tek nokta.

**Düzeltme mekanizması ilk kez çalıştı:** "UYUMLU, DÜZELTME ŞARTIYLA" sonucu daha önce hiçbir testte tetiklenmemişti. HC ve DC'de tetiklendi: Kurul Başkanı yalnızca ilgili adımları düzeltti, düzeltmeyi öneren denetçi (14, süre ve usul) değişen adımları kontrol edip onayladı, tam tur açılmadı.

**Anahtar hakkında not:** HC ve DC'nin dört değerlendiricisi de anahtarın C5 maddesindeki "HMK 107/2" atfının, HMK 107'nin 7589 sayılı Kanunla kaldırılmasından sonra eksik kaldığını yazdı; raporlar yeni HMK 109/4'ü doğru işlemişti. Bir değerlendirici bunu mevzuat.gov.tr metninden doğruladı. Anahtar güncellenmeli.

**Raporlar hâlâ uzun.** 2.086-3.049 kelime. Tam kurulun 3.000-4.300 kelimesinden kısa, ama şablondaki kelime bütçesinin (hâkim 1.800, avukat 1.500) üstünde.

## 3. Rapor uzunluğu sınırları (0.7.0'da eklendi)

İlk raporlar 2.086-3.049 kelimeydi ve şablondaki bütçeyi aşıyordu. Bunun üzerine:
- Kademe ve kullanıcı tipine göre **kesin kelime sınırları** kondu (rapor dosyasının tamamı için; Hızlı: vatandaş 600, avukat 1.000, hâkim/savcı 1.200, akademisyen 1.500; Dengeli için daha yüksek). Sonradan, kullanıcının kararıyla, **Tam kurulda kelime sınırı kaldırıldı**; sınırlar ve uzunluk denetimi yalnızca Dengeli ve Hızlı'da geçerlidir.
- Kurul süreci (kim neyi savundu, turlar, yorumcu tablosu, kaynak listesi) ayrı bir **Süreç Dosyası**'na taşındı; raporda yalnızca 120 kelimelik bir Ek kalıyor.
- Rapor yazıldıktan sonra **uzunluk denetimi** yapılıyor: `wc -w` ile sayılıyor, aşarsa belirli bir sırayla kısaltılıyor. Tavsiye adımları, güç etiketleri, 🔎 işaretleri, kritik alıntılar, süreler ve uyarılar hiçbir zaman kısaltılmıyor.

Aynı dört çalıştırmanın raporları, kurul süreci değiştirilmeden, yalnızca rapor adımı yeni kurallarla yeniden yazdırıldı ve **yeni iki değerlendiriciye** (eski puanları görmeden) puanlatıldı:

| Çalıştırma | Sınır | Eski rapor | Yeni rapor | Eski puan | Yeni puan |
|---|---|---|---|---|---|
| HA Hızlı · savcı | 1.200 | 3.049 | **1.200** | 5,5/6 · 5,5/6 | **5,5/6 · 5,5/6** |
| HB Hızlı · hâkim | 1.200 | 2.577 | **1.199** | 4,5/5 · 4,5/5 | **4,5/5 · 4,5/5** |
| HC Hızlı · avukat (ilk deneme) | 1.000 | 2.086 | **999** | 5/5 · 5/5 | 4,5/5 · 4,5/5 |
| HC Hızlı · avukat (kural düzeltildikten sonra) | 1.000 | | **998** | | **5/5 · 5/5** |
| DC Dengeli · avukat | 1.200 | 2.204 | **1.198** | 5/5 · 5/5 | 4,5/5 · 5/5 |

**Bulgular:**
1. Raporlar %50-60 kısaldı ve dördü de sınıra uydu. Hiçbir raporda zorunlu madde, güç etiketi ya da "bağlayıcı değildir" notu kaybolmadı; hata satırı hiçbirinde yok.
2. **İlk denemede kısaltma bir içerik kaybına yol açtı.** HC'de, kullanıcının öncülünü düzelten cümle kaldı ama **nedeninin dayanağı** (içtihadı birleştirme kararının bağlayıcılığı) kısaltılırken düştü. Bunun üzerine "asla kısaltılmayacaklar" listesine "öncülü düzelten cümle ve neden yanlış olduğunun dayanağı" eklendi. Aynı rapor bu kuralla yeniden yazılınca iki yeni değerlendirici de 5/5 verdi.
3. DC'deki yarım puan bir değerlendiricinin kararıdır: rapor izin ücretinde 5 yıllık zamanaşımını "resmî metinden okunamadı" diye işaretlemişti; diğer değerlendirici 5/5 verdi. Bu bir içerik kaybı değil, dayanağın dürüstçe işaretlenmesi.
4. **Okunurluk:** Değerlendiricilerin çoğu kısa raporu "hızlı okunuyor, ama sembol ve kısaltma yoğun" buldu; biri bölüm numaralarının atladığını yazdı. Şablona numaralandırma, kısaltmaların açık yazılması ve sembollerin yalnızca tablonun güç sütununda kullanılması kuralları eklendi. Bu son okunurluk kuralları yalnızca HC'nin üçüncü raporunda denendi.



1. **Testi kurul oturumu yürütmedi.** Bağımsız testlerde kurul ayrı oturumlarda, anahtardan habersiz çalışmıştı. Burada süreci bu oturumdaki yürütücü ajan (Claude) adım adım yürüttü. Yürütücü, A ve B'nin cevabını zor hata testinden biliyordu. Bilginin sızmaması için yürütücünün skill'de kendisinin yaptığı üç iş (Kaynak Dosyası'nı birleştirmek, son kontrol, rapor yazmak) ayrı ajanlara verildi; yürütücü yalnızca istemleri skill metninden kurup dosya taşıdı ([kur.py](kur.py)). Ajan istemlerinde yürütücünün eklediği bir ipucu yoktur, ama bu ayrı oturum kadar güçlü bir bağımsızlık değildir.
2. **Girdiler yeniden kuruldu.** Bağımsız testteki kullanıcı mesajları kelimesi kelimesine kayıtlı değildi; bir ajan, cevap içermeyecek şekilde soruları raporlardaki "Soru ve Olay" bölümünden yeniden yazdı. Kritik olgu sorularının cevapları girdide hazır verildi (0.6. adım).
3. **Örneklem küçük.** Her kademe her soruda bir kez çalıştı. Dengeli kademe doğal testte yalnızca C'de çalıştı.
4. **Hızlı alt paneli ayrıca çalıştırılmadı** (zor hata testi). İstemler aynı olduğu için Dengeli panelin cevaplarından alındı; yalnızca Yorumcular Başkanı ayrı çalıştı.
5. **İki ajan cevabını kaydetmeyi unuttu** (HB üye 2, DC üye 5). Aynı ajandan, yeni araştırma yapmadan, aynı cevabı dosyaya yazması istendi.
6. **Hiçbir kademede 2. tur (itirazın kurula dönmesi) tetiklenmedi.** Zor hata testinde yalnızca yorumcu katmanı sınandı.
