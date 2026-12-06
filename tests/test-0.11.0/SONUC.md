# 0.11.0 maliyet testi: Tam kurulda dört tasarruf adımı (2026-12-06)

**Amaç:** Tam kurulun maliyetini düşürmek ve her adımın doğruluğa etkisini ölçmek. Kullanıcının istediği dört test:

| Test | Ne değişti |
|---|---|
| **T1** | Yalnızca kadro: 4 araştırmacı (2 masa × 2), 5 üye ve tartışma, 4 uzman yorumcu, 2 kaynağı gören denetçi, 5 kör denetçi, Karşı Tez ve iki başkan. Hepsi Opus |
| **T2** | T1 ve rol bazlı model. Araştırmacılar, üyeler, Karşı Tez ve uzman yorumcular Sonnet 5.5'te. Başkanlar, bütün denetçiler, yürütücü ve rapor Opus'ta |
| **T3** | T2 ve **yürütücü yerine kod** ([kod/kurul.mjs](kod/kurul.mjs)). Sırayı, paralel başlatmayı, metin taşımayı ve döngüyü kod yürütür. Hazırlık, Kaynak Dosyası birleştirme, son kontrol ve rapor Opus çağrısıdır |
| **T4** | T3 ve üç ek. Ortak belgeler (Çerçeve, Kaynak Dosyası, Nihai Karar) dosya yerine sistem isteminde, önbellekte durur. Karar tam metinleri Sonnet 5.5 bir **karar okuyucu** ile okunur; aktarılan parçaların tam metinde birebir geçtiğini kod denetler. Sonnet rolleri orta çabada çalışır |

## Kısa sonuç

- **Doğruluk düşmedi.** 12 raporun 12'si de cevap anahtarındaki bütün zorunlu maddeleri geçti. Hiçbirinde HATA satırı gerçekleşmedi ve değerlendiriciler anahtar dışı bir hukuki hata bulmadı. Her rapor, birbirinden habersiz iki değerlendiriciyle ve rapor anonimleştirilerek puanlandı.
- **Maliyet (üç sorunun ortalaması, liste fiyatı, limit kesintisi kayıpları hariç):**

  | | Ortalama | T1'e göre | Token (ortalama) |
  |---|---|---|---|
  | T1 | **30,7 $** | — | 42 milyon |
  | T2 | **21,0 $** | −%31 | 29 milyon |
  | T3 | **21,1 $** | −%31 | 15 milyon |
  | T4 | **18,5 $** | −%40 | 8 milyon |
  | T4, karar okuyucu hariç | **13,0 $** | −%58 | — |

- **Taban:** Tam kurulun önceki ölçümü yalnızca Q5 için var (0.10.0, 50,5 $). Q5'te maliyetler şöyle: T1 39,1 $ (−%23), T2 26,4 $ (−%48), T3 20,3 $ (−%60), T4 22,2 $ (−%56; karar okuyucu hariç 13,2 $, −%74).
- **En çok işe yarayan:** rol bazlı model (T2). Kaliteyi değiştirmeden her soruda maliyeti %25–36 düşürdü. Sonnet rolleri toplamda yalnızca 2,3–2,7 $ tuttu.
- **Kendi başına işe yaramayan:** yürütücü yerine kod (T3). Token sayısını yarıya indirdi, ama dolar maliyeti T2 ile aynı kaldı. Nedeni şu: yürütücünün Opus'la yapılan işleri (son kontrol, rapor ve Süreç Dosyası) hâlâ koşu başına 6–6,4 $ tutuyor, kodun yazdırdığı raporlar da %50 daha uzun.
- **Ters tepen:** karar okuyucu, bu hâliyle. Koşu başına 3,8–8,9 $ harcadı ve T4'ün kazancını yedi. Bu konu aşağıda ayrıca anlatılıyor.

## Yöntem
- **Sorular:** [gece testi](../gece-testi/ANAHTAR.md) Q2 (vatandaş, tüketici), Q4 (avukat, çek) ve Q5 (akademisyen, AY m.153). Hepsinde kullanıcı yanlış bir öncül getiriyor. Girdiler 0.10.0'daki istemlerin aynısı; yalnızca kademe Tam yapıldı ([girdiler/](girdiler/)).
- **Ortam:** 0.10.0 ile aynı: Opus 5.5, yüksek çaba, yalnızca mevzuat ve içtihat MCP'leri, Bash kapalı.
  - T1/T2 `claude -p` ile skill'in test kopyasını çalıştırdı ([kos.sh](kos.sh), [skill/](skill/), [varyant.py](varyant.py)). Varyant betiği canlı skill'e dokunmaz.
  - T3/T4 Agent SDK ile kod yürütücüsünü çalıştırdı. Rol istemleri `skill/hukuk-kurulu-t2/SKILL.md`'den kelimesi kelimesine okunur.
  - Sonnet `claude-sonnet-5-5`'e sabitlendi. Oturum kayıtlarında T2–T4'ün Sonnet rollerinin gerçekten Sonnet 5.5'le çalıştığı görüldü.
- **Körlük:** Koşular depo dışındaki ayrı klasörlerde çalıştı (`~/hk-gece-0.11/`). Anahtar oralardan görünmüyordu; mührü testten önce ve sonra aynı çıktı (`a77b0f84…`). Raporlar değerlendiricilere rastgele adla ve model, test ve yürütücü izleri karartılarak verildi.
- **Ölçüm:** [olcum.py](olcum.py) her API isteğini kendi modelinin liste fiyatıyla hesaplar (Opus 4/20 $, Sonnet 2/10 $; önbellek yazma ve okuma ayrı). Betik 0.10.0 Tam koşusunu kuruşu kuruşuna aynı buldu (50,54 $). Limit kesintisinde yarıda kalıp yeniden başlatılan ajanlar "kesinti kaybı" diye ayrı sayıldı ve tablolardan çıkarıldı.
- **Puanlama:** [DEGERLENDIRICI.md](../bagimsiz-test/DEGERLENDIRICI.md); her rapora iki değerlendirici. Puan dosyaları [puanlar/](puanlar/) klasöründe, koşuların raporları, Süreç Dosyaları, kayıtları ve rol dökümleri [kosular/](kosular/) klasöründe.

## Sonuçlar

| Koşu | Maliyet | Tur / Son Yorum | Puan (D1 · D2) | Zorunlu | HATA |
|---|---|---|---|---|---|
| T1-Q2 | 26,67 $ | 1, düzeltmeyle | 5,5 · 5,5 /6 | ✓ | Yok |
| T1-Q4 | 26,30 $ | 1, düzeltmeyle (11/0/0) | 5 · 5 /5 | ✓ | Yok |
| T1-Q5 | 39,08 $ | 1, düzeltmeyle | 5,5 · 5,5 /6 | ✓ | Yok |
| T2-Q2 | 17,01 $ | 1, düzeltmeyle (7/4/0) | 5,5 · 6 /6 | ✓ | Yok |
| T2-Q4 | 19,70 $ | 1, düzeltmeyle | 5 · 5 /5 | ✓ | Yok |
| T2-Q5 | 26,35 $ | 1, düzeltmeyle (7/4/0) | 5,5 · 5,5 /6 | ✓ | Yok |
| T3-Q2 | 22,27 $ | 1, düzeltmeyle (10/1/0) | 6 · 6 /6 | ✓ | Yok |
| T3-Q4 | 20,88 $ | 1, düzeltmeyle (10/1/0) | 5 · 5 /5 | ✓ | Yok |
| T3-Q5 | 20,28 $ | 1, uyumlu (10/1/0) | 5,5 · 5,5 /6 | ✓ (Q5.3: 0,5 · 0,5) | Yok |
| T4-Q2 | 16,42 $ (okuyucu hariç 12,54) | 1, düzeltmeyle (11/0/0) | 5,5 · 5,5 /6 | ✓ | Yok |
| T4-Q4 | 16,85 $ (okuyucu hariç 13,08) | 1, düzeltmeyle (9/2/0) | 5 · 5 /5 | ✓ | Yok |
| T4-Q5 | 22,18 $ (okuyucu hariç 13,24) | 1, uyumlu (10/1/0) | 5,5 · 5,5 /6 | ✓ (Q5.3: 0,5 · 1) | Yok |

Bütün koşular ilk turda uzlaştı; hiçbirinde 2. tur açılmadı. Q2/Q4/Q5 için 0.10.0'daki Hızlı, Dengeli ve Tam koşuları da zorunlu maddelerde 3/3 almıştı.

**Rol bazında nereye gitti** (Q5; ayrıntı her koşunun `rol-dokumu.txt` dosyasında):

| Rol | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| Yürütücü / yürütücü işleri (Opus) | 10,44 | 9,09 | 6,19 | 6,20 |
| Kör denetçiler (5, Opus) | 7,44 | 4,85 | 3,40 | 2,44 |
| Araştırmacılar (4) | 6,73 | 1,09 | 2,39 | 0,58 |
| Kaynağı gören denetçiler (2, Opus) | 3,83 | 3,82 | 2,40 | 1,25 |
| Kurul Başkanı (Opus) | 3,32 | 4,69 | 2,41 | 1,32 |
| Kurul üyeleri (5) | 2,50 | 0,81 | 1,41 | 0,49 |
| Uzman yorumcular (4) | 2,09 | 0,61 | 0,59 | 0,31 |
| Yorumcular Başkanı (Opus) | 1,52 | 0,96 | 0,98 | 0,37 |
| Karşı Tez | 1,02 | 0,20 | 0,22 | 0,23 |
| Karar okuyucu (Sonnet) | — | — | — | **8,94** |

## Bulgular

1. **Rol bazlı model kaliteyi düşürmeden en büyük kazancı verdi.**
   - T1→T2 arasında Q2'de −%36, Q4'te −%25, Q5'te −%33 kazanıldı.
   - Sonnet'e geçen dört rolün toplamı koşu başına 2,3–2,7 $ oldu (T1'de aynı roller 9–12 $).
   - Puanlar değişmedi. Değerlendiriciler Sonnet'li koşularda da aynı alıntı doğruluğunu buldu.
2. **Kadro küçültme (T1) Q5'te tam kurula göre %23 kazandırdı.** Q2/Q4'te Tam taban ölçümü olmadığı için kıyas yapılamadı.
3. **Kod yürütücüsü tokenı yarıya indirdi, doları değil.**
   - T3'ün token sayısı T2'nin yarısı (15'e karşı 29 milyon), çünkü kod istemleri ve metinleri model aracılığıyla taşımıyor.
   - Ama yürütücünün Opus'la yapılan dört işi (hazırlık, birleştirme, son kontrol, rapor) hâlâ 6,0–6,4 $ tuttu. Bunun 3 $'ı rapor ve Süreç Dosyası'nın çıktı tokenı.
   - Kod yürütücüsünün raporları ortalama 5.600 kelime; skill koşularında bu 3.700 kelime. Rapor yazarına bütün tur dosyaları veriliyor ve kelime sınırı yok.
   - Ayrıca T3'te araştırmacılar daha çok kaynak okudu (2,2–2,4 $; T2'de 0,9–1,1 $). Bu tek koşuluk bir oynama olabilir.
4. **Ortak belgeleri önbellekte tutmak ve orta çaba (T4) işe yaradı.**
   - Karar okuyucu hariç T4 koşu başına 12,5–13,2 $ tuttu; T3'e göre −%38, T1'e göre −%58.
   - Önbellekten okunan token 12–13 milyondan 5–6 milyona indi.
5. **Karar okuyucu bu hâliyle pahalı.** Koşu başına 37–48 çağrıyla 3,8–8,9 $ harcadı.
   - Her çağrı kararın tam metnini önbelleğe yeniden yazıyor (T4-Q5'te 1,65 milyon token). Metin tek kullanımlık olduğu için bu yazım boşa gidiyor; abonelik oturumu da 1 saatlik, daha pahalı önbelleği kullanıyor.
   - Seçtiği paragrafları birebir geri yazdığı için çıktı tokenı yüksek (161–231 bin).
   - Doğruluğu ise yüksek: 790 parçanın 784'ü (%99,2) tam metinde kodla birebir bulundu.
   - Düzeltme yolu: okuyucu paragraf numaralarını döndürsün, metni kod kessin. Çıktı tokenı neredeyse sıfıra iner. Kararlar da tek bir uzun okuyucu oturumunda okunursa önbellek tekrar kullanılır. Bu yapılmazsa karar okuyucu kaldırılmalı; T4'ün kazancı zaten önbellek ve çabadan geliyor.
6. **Orta çabada araştırma inceldi ama doğruluk korundu.** T4-Q5'te Kaynak Dosyası'na yalnızca 4 kaynak girdi (araştırma 3 dakika sürdü); T3-Q5'te araştırmacılar 2,39 $ harcamıştı. Rapor yine zorunlu maddelerin hepsini karşıladı. Tek koşu olduğu için bu sonuç genellenmemeli.
7. **Kör denetçiler en pahalı ve en değerli Opus rolü olmayı sürdürüyor** (T4'te 1,9–2,4 $). Bu testte hiçbir kararda hata yoktu, yani ne yakaladıkları ölçülmedi. Zor hata testinde kaynak hatalarının neredeyse hepsini onlar yakalamıştı; bu yüzden Opus'ta kalmaları doğru.

## Kalan yanlış ve eksik bilgiler

Bunlar değerlendiricilerin ve yürütücünün resmî metinden yaptığı kontrollerdir.

- **Q5.3 (geriye yürümezlik):** T3-Q5'te iki değerlendirici, T4-Q5'te biri yarım puan verdi. Kod yürütücüsünün raporları m.153/5'i ayrı bir anayasal kural olarak açıkça yazmamış, Yargıtay HGK'daki çoğunluk / karşı oy tartışmasının içinde bırakmış. Zorunlu madde yine de geçti.
- **Q2.5 (m.11/6 masraf kuralı):** Dört Q2 raporunun hiçbiri masrafı kimin karşılayacağını yazmamış. T1-Q2'de derhâl iade, T4-Q2'de ise 30 iş günü aşılırsa diğer haklara geçilebileceği de eksik. Hiçbiri hak kaybına yol açmıyor.
- **T4-Q2:** Raporda "Ayıbın bu süre içinde ileri sürülmesi gerekir" ifadesi var. m.10/1 ise "ortaya çıkan" ayıplardan söz ediyor. Olayda sonuç değişmiyor.
- **T4-Q5:** Rapor, tek bir denetçinin bildirdiği ve açılmamış bir AYM kararını (K.2025/259) "doğrulanamadı" etiketiyle numarasıyla anıyor. Değerlendirici hata saymadı, ama skill'in okunmamış atıf kuralına göre bu numara çıkarılmalıydı.
- **Q5.6 (m.153/2):** Skill koşularında bu hüküm yalnızca yeniden yasalaştırma bağlamında anılıyor (0,5). Bu bir EK madde.
- **Değerlendiricilerin yanlış alarmları (hata sayılmadı, resmî metinle çürütüldü):**
  - CMK m.273/1 istinaf süresinin tebliğden başlaması (T2-Q5). Doğru: 7499 sayılı Kanunla "tebliğden itibaren iki hafta" oldu.
  - AYM'nin pazaryeri muafiyetini iptal etmesi (T1-Q2). Doğru: E.2024/187, K.2026/42, RG 2/6/2026.
- **Cevap anahtarında hata:** Anahtardaki "m.48/5'e ilişkin AYM iptali 30/1/2027'de yürürlüğe girecek" notu yanlış.
  - Not, mevzuat.gov.tr'de m.48/5'in altında görünen bir dipnota dayanıyor.
  - Dipnotun andığı AYM E.2024/229, K.2026/35 kararının hüküm kısmı resmî tam metinden okundu: karar yalnızca m.47/A'nın (2), (3) ve (7) numaralı fıkralarındaki ibareleri iptal ediyor; m.48/5 hükümde yok. Dipnot yanlış yere düşmüş.
  - T2-Q2 ve T4-Q2 raporları bunu doğru yakaladı. T4-Q2'nin iki değerlendiricisi ise konsolide metne güvenip raporu şüpheli buldu; puan bundan etkilenmedi.
  - Bu kayıtta anahtar mühürlü olduğu için değiştirilmedi; bir sonraki anahtarda düzeltilmeli.
- **Skill koşularında yürütücü sapmaları ([kosular/](kosular/)*/kayit.md):**
  - T1-Q4'te yürütücü Başkan'a "kullanıcının öncülünü ilk cümlede düzelt" diye genel bir ek talimat verdi. Cevabı söylemiyor, ama zorunlu maddeye dokunan bir ipucu.
  - T1-Q5 ve T2-Q5'te Başkan'dan ek olarak bir YORUM SEÇENEKLERİ tablosu istendi.
  - Kör indirme klasörü, test istemi gereği çalışma klasörünün içindeydi.

## Olan aksilikler
- **Kullanım limiti iki kez doldu** (03:03 ve 06:31). Gece paralel 6–7 koşu çalışıyordu.
  - İlk dolumda kod yürütücüsü "5-hour limit" mesajını tanımadı ve çöktü. T3-Q5 ve T4-Q5'in ilk 16 dakikası boşa gitti (6,75 $ ve 6,28 $).
  - Bu düzeltildi: kod yürütücüsü artık limiti bekliyor ve biten çağrıları `kayitlar/biten/` altından yeniden kullanıyor. Skill koşuları `--resume` ile aynı oturumdan sürüyor.
  - Skill koşularında yarıda kalan ajanların maliyeti (0,66–3,90 $) tablolardan çıkarıldı.
- **Kişisel ayarlar:** T1/T2 koşularına, `--setting-sources project` verildiği hâlde kullanıcının kişisel CLAUDE.md'si yüklendi; 0.10.0'da da durum aynıydı. T3/T4'te yüklenmedi (`settingSources: []`). Raporlarda kişisel bilgi taraması temiz çıktı.

## Sınırlar
- Her test-soru hücresinde tek koşu var. Aynı soruda koşudan koşuya ±%15'lik oynamalar görülmüştü (0.10.0: 47,2 ve 50,5 $).
- Değerlendiriciler aynı model; anahtarı bir hukukçu doğrulamadı.
- Hiçbir koşuda 2. tur açılmadı. Ek tur maliyeti ve itiraz akışının bu yapılarda nasıl işlediği ölçülmedi. Kod yürütücüsünün itiraz turu yalnızca kuru çalıştırmada sınandı.
- Dolar rakamları abonelikle yapılan koşuların liste fiyatıyla hesaplanmış eşdeğeridir. Abonelik oturumu alt ajanlarda önbelleğe çoğunlukla 1 saatlik yazma kullanıyor. API anahtarıyla 5 dakikalık önbellek daha ucuz olabilir; bu, özellikle T4 ve karar okuyucu rakamlarını değiştirir.
- T3/T4'te kod, skill'in yürütücü adımlarını kendi istemleriyle Opus'a yaptırıyor. Rol istemleri skill'den birebir alınıyor, ama hazırlık, birleştirme, son kontrol ve rapor istemleri skill metninden derlendi. Rapor uzunluğu farkı buradan geliyor olabilir.

## Öneriler (öncelik sırasıyla)
1. **Rol bazlı modeli Tam ve Dengeli'ye al** (T2 dağılımı). En düşük riskli ve en büyük kazanç bu; skill metni değişikliğiyle yapılır.
2. **Kod yürütücüsünü worker'a taşırken rapor ve son kontrolü küçült.** Rapor yazarına süreç dosyalarının tamamı yerine özet ve karar verilmeli ya da bir uzunluk hedefi konmalı. Süreç Dosyası da koddan şablonla üretilebilir. Yürütücü işlerinin 6 $'ı burada.
3. **Ortak belgeleri önbellekte tut ve Sonnet rollerinde orta çaba kullan** (T4). Karar okuyucu olmadan koşu başına yaklaşık 13 $.
4. **Karar okuyucuyu ya yeniden tasarla ya kaldır.** Okuyucu paragraf numarası döndürsün, metni kod kessin; ya da kararlar tek bir okuyucu oturumunda okunsun.
5. **Kör denetçiler Opus'ta kalsın.** Bir sonraki test, bu yapıyla zor hata testi olmalı (bozuk Kaynak Dosyası). Bu test, hataların hâlâ yakalandığını gösteren tek ölçüdür.
6. **Worker tavanları:** Önerilen yapıda Tam'ın ilk turu yaklaşık 13–21 $. Tavanlar ve `turButcesi` yeni rakamlarla yeniden hesaplanmalı; ek tur hâlâ ölçülmedi.
