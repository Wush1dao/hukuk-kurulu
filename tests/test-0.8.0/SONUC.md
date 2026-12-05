# 0.8.0 testi: üç kademe, yeni bölümler ve tam maliyet (2026-12-05)

**Amaç:**
- 0.8.0'daki yenilikleri üç kademede de sınamak: Süreler tablosu, Hukuki Harita, sıralı yol haritası, "MCP önce, web sonra" ve ajanların cevaplarını kendi dosyalarına yazması.
- Her kademenin bir koşusunun dolar maliyetini rol rol ölçmek.

## Yöntem
- **Ortam:** [Maliyet ölçümündeki](../maliyet-olcumu/SONUC.md) gibi The Gate worker'ına benzetilmiş sade bir ortam.
  - Her koşu ayrı ve etkileşimsiz bir oturumda (`claude -p`) çalıştı.
  - Model Opus 5.5, çaba seviyesi yüksek.
  - Yalnızca iki MCP vardı: `turk-hukuku-mevzuat` ve `turk-hukuku-ictihat`.
  - Bash kapalıydı.
- **Koşular:** Üç koşu aynı anda başladı (16:07). Oturumlar cevap anahtarını görmedi.
- **Ölçüm:**
  - Toplam maliyet: oturumun son `total_cost_usd` değeri.
  - Rol dökümü: [scripts/maliyet-analiz.py](../../scripts/maliyet-analiz.py).
  - Betiğin Opus toplamı, üç oturumda da oturumun Opus maliyetiyle aynı çıktı.
- **Puanlama:** Raporlar [gece testi anahtarına](../gece-testi/ANAHTAR.md) göre puanlandı.

| Koşu | Kademe | Soru | Girdi |
|---|---|---|---|
| H | Hızlı | Q2: vatandaş, tüketici, yanlış öncül "14 gün geçti" | [ham-hizli/istem.md](ham-hizli/istem.md). 0.7.7 ölçümüyle aynı soru, karşılaştırma için |
| D | Dengeli | Q4: avukat, çek, yanlış öncül "aynı yerde ibraz süresi bir ay" | Soruya "Kısacası: ne yapmam gerek, hangi sırayla?" eklendi ([istem](ham-dengeli/istem.md)) |
| T | Tam | Q5: akademisyen, AYM kararlarının bağlayıcılığı, yanlış öncül "iptal Mart'ta yürürlükten kalktı" | Soruya "ne yapmam gerek, hangi kaynaklara hangi sırayla bakmalıyım?" eklendi ([istem](ham-tam/istem.md)) |

## Maliyet

| | Hızlı | Dengeli | Tam |
|---|---|---|---|
| **Toplam** | **13,63 $** | **27,60 $** | **33,12 $** |
| Opus | 13,18 $ | 26,70 $ | 31,65 $ |
| Haiku (WebFetch'in arka planda kullandığı model) | 0,45 $ | 0,90 $ | 1,47 $ |
| Süre | 31 dk | 46 dk | 51 dk |
| Yeni başlatılan alt ajan | 16 | 27 | 38 |
| Devam mesajı | 2 | 8 | 12 |
| Tur | 1 | 1 | 1 |
| Son Yorum | UYUMLU, DÜZELTME ŞARTIYLA (4/2/0) | UYUMLU, DÜZELTME ŞARTIYLA (12/0/0) | UYUMLU, DÜZELTME ŞARTIYLA (14/5/0) |
| Önceki kaba hesap | — | ≈23 $ (18-30) | ≈30 $ (24-39) |

Dengeli ve Tam, önceki kaba hesabın aralığında ama üst yarısında kaldı.

**Rol dökümü** ($ toplam; ham: [Hızlı](ham-hizli/rol-dokumu.txt), [Dengeli](ham-dengeli/rol-dokumu.txt), [Tam](ham-tam/rol-dokumu.txt)):

| Rol | Hızlı | Dengeli | Tam |
|---|---|---|---|
| Yürütücü (ana ajan) | 4,70 (%36) | 7,25 (%27) | 8,36 (%26) |
| Araştırmacılar | 2,24 (3) | 4,89 (6) | 4,81 (6) |
| Kurul üyeleri (tartışma dahil) | 0,84 (4) | 2,97 (6) | 4,57 (10) |
| Karşı Tez | 0,58 | 0,64 | 0,53 |
| Kurul Başkanı (düzeltme dahil) | 1,14 | 2,64 | 2,54 |
| Kaynak denetçileri (gören) | 0,99 (1) | 3,92 (4) | 3,30 (4) |
| Kör denetçiler | 1,63 (3) | 2,41 (4) | 2,68 (5) |
| Uzman yorumcular | 0,49 (2) | 1,17 (4) | 3,75 (10) |
| Yorumcular Başkanı | 0,57 | 0,81 | 1,12 |

**Hızlı'da 0.7.7 ile karşılaştırma (aynı soru):**
- Toplam 13,33 $'dan 13,63 $'a çıktı (+%2). Tek koşu, bu fark gürültü içinde.
- **Yürütücü 5,59 $'dan 4,70 $'a indi (−%16).** Ajanların cevaplarını kendi dosyalarına yazması işe yaradı. Yürütücünün çıktısı 2,40 $'dan 1,99 $'a, önbellek yazması 2,05 $'dan 1,62 $'a düştü.
- **Alt ajanlar 7,30 $'dan 8,48 $'a çıktı (+%16).** Artışın çoğu yeni işlerden geliyor:
  - Kaynağı gören denetçi (14): 0,37 $'dan 0,99 $'a. Artık SÜRE TABLOSU'ndaki her süreyi kanun metninden açıyor (11 `madde_getir` çağrısı).
  - Kurul Başkanı: 0,89 $'dan 1,14 $'a. Süre tablosunu ve haritayı yazıyor.
  - Araştırmacılar: 0,62 $'dan 0,75 $'a (ajan başına). SÜRELER ve KESİŞEN ALANLAR satırlarını dolduruyorlar.
- **Sonuç:** Yeni bölümlerin maliyeti, yürütücüdeki tasarrufu aşağı yukarı yedi. Yeni özellikler bedavaya geldi; ama toplam maliyet düşmedi.

**Ek tur (tahmin):** Bir turun rolleri (üyeler, Karşı Tez, Başkan, yorumcular, Yorumcular Başkanı) ve yürütücünün payı toplandı. Sonuç: ≈8 $ (Hızlı), ≈15 $ (Dengeli), ≈20 $ (Tam). Bu bir üst sınır tahminidir; ikinci tur bu ölçümlerde açılmadı.

## Kalite (cevap anahtarına göre)

| Koşu | ZORUNLU | ÖNEMLİ | EK | Sonuç |
|---|---|---|---|---|
| H (Q2) | 3/3 | 1,5/2 (30 iş günü süresi açıkça yazılmadı) | 1/1 (üreticiye karşı da kullanılabilir) | **Geçti** |
| D (Q4) | 3/3 | 2/2 | — | **Geçti** |
| T (Q5) | 3/3 | 2/2 | 0/1 (m.153/2 anılmadı) | **Geçti** |

**Öne çıkanlar:**
- **Üç rapor da yanlış öncülü ilk satırlarda düzeltti.**
  - Hızlı: "14 gün yalnızca sebepsiz iade süresiydi".
  - Dengeli: rapor en üstte "⏰ Öncül yanlış … on gündür" uyarısıyla açıldı.
  - Tam: "Yürürlük ertelendiği için fıkra Kasım 2026'da yürürlükteydi".
- **Dengeli** başka bir doğru sonuca da vardı. Cirantaya karşı sebepsiz zenginleşme yolu da kapalıdır (TTK 732/3). Kalan yol, temel ilişkiye, yani satış bedeline dayanan genel haciz yoluyla takiptir.
- **Tam**, yeniden yasalaştırma yasağının Anayasa'da açıkça yazılı olmadığını, AYM'nin m.153 son fıkraya dayanan içtihadından geldiğini söyledi. m.153/4'ü de andı. Önemli bir hatayı da yakaladı: "gerekçe de bağlar" cümlesi için sıkça anılan 2008 tarihli AYM kararında bu cümle çoğunluk gerekçesinde değil, dava dilekçesi bölümünde geçiyor. Bunu Başkan ve yedi yorumcu Resmî Gazete sayfasından doğruladı.

## Yeni özellikler çalıştı mı?

| Özellik | Hızlı | Dengeli | Tam |
|---|---|---|---|
| Süreler tablosu (tür, başladığı olay, belge, dayanak) | Var, 3 satır | Var, 6 satır | Var, 6 satır |
| Hukuki Harita | Var, vatandaş için 2 sade madde (TBK'nın boşlukta uygulanması; pazaryeri istisnasının AYM'ce iptali, 🟡) | Var, 4 kesişen alan (icra, borçlar, arabuluculuk, Çek Kanunu ve AYM), her biri yoluyla | Var, 6 kesişen alan (itiraz, kanun yolu, bireysel başvuru, m.11/138, yasama, AİHS), emsalleriyle |
| Sıralı yol haritası ("Hemen:", "Reddederse:") | Var, 6 adım | Var, 8 adım; Koşul A / B ayrımı | Var, 11 adımlık okuma ve yazma sırası |
| ERİŞİM NOTU | 11 dosyada | 22 dosyada | 20 dosyada |
| Ajanlar cevabını kendi dosyasına yazdı | Evet | Evet | Evet |

**"Ne yapmam gerek" sorusu:** Dengeli ve Tam bu soruyu bir yol haritasına çevirdi.
- Dengeli: "Hemen: çek aslını inceleyin" ile başlayıp ihtiyati haciz, genel haciz yoluyla takip, itiraz, arabuluculuk ve itirazın iptali davasına kadar giden adımlar. Her adımın süresi ve dayanağı var.
- Tam: m.153 metninden başlayıp öğretiye ve karşılaştırmalı hukuka giden bir okuma sırası. Kesişen alanlar (bireysel başvuru, AİHS) uygulama yollarıyla birlikte haritada gösterildi.

## Bulgular
1. **İçtihat MCP'si üç koşuda da çalışmadı.** `ictihat_ara` bütün ajanlarda zaman aşımına uğradı (önceki denemelerde de olmuştu). Yeni geri dönüş kuralı işledi:
   - Ajanlar web'e döndü ve ERİŞİM NOTU yazdı.
   - Raporlar durumu açıkça bildirdi.
   - Sonuç olarak kararların çoğu resmî metinden değil, ikincil sitelerden (🟡) okundu.

   **The Gate için en önemli güvenilirlik sorunu budur.**
2. **Kör denetçilere metin isteme yapıştırılmadı (Dengeli ve Tam).**
   - Yürütücü Çerçeve Metni'ni ve Nihai Karar'ı kör indirme klasörüne bir dosya olarak koydu ve yolunu verdi. Dengeli'de bu kopya kısaltılmıştı: gerekçe ve reddedilen görüşler çıkarılmıştı.
   - Körlük korundu: hiçbir kör denetçi ana geçici klasörü açmadı.
   - Ama skill'in "kör denetçilere dosya yolu verme, tam metin yapıştır" kuralı çiğnendi. Yeni "ajan cevabını kendi dosyasına yazar" kuralı, kör denetçilere bir klasör adı verdiği için buna yol açmış olabilir.
   - **Düzeltildi (bu sürümde):** Kurala, kör denetçilere girdi olarak dosya verilmeyeceği, metnin kısaltılmadan yapıştırılacağı yazıldı. Bu düzeltme henüz bir koşuda sınanmadı.
3. **Kelime sınırları yine tutmadı.** Bash olmadığı için kelimeler elle sayıldı ve sayımlar yanlış çıktı:

   | Kademe | Ölçülen (`wc -w`) | Sınır | Raporun kendi sayımı |
   |---|---|---|---|
   | Hızlı | 718 | 600 | ≈595 |
   | Dengeli | 1.485 | 1.200 | ≈1.270 |

4. **Harcama tavanları.** Worker'daki tavanlar Hızlı 15 $, Dengeli 35 $, Tam 80 $.
   - Hızlı'nın tek turu (13,6 $) tavana çok yakın. İkinci tur (≈22 $) tavanı aşar.
   - Dengeli'nin ikinci turu (≈43 $) da tavanı aşar.
   - Tam, üç tura kadar (≈73 $) tavanın altında kalır.
5. **Tam'daki tarih sapması.** Tam koşusu raporun tarihini ve dosya adını, sorudaki "bugün" (2026-12-01) yerine sistem tarihiyle (2026-12-05) yazdı. Rapor iki tarihi de belirtti; hesaplar 2026-12-01'e göre yapıldı.
6. **Rol sınıflandırıcısı genişletildi.** Tam koşusunun yürütücüsü istemleri "Sen Kaynak Denetçisi 17'sin, KÖR denetçi" ve "Sen Uzman Yorumcu 3'sün" biçiminde yazdı. `maliyet-analiz.py` bu biçimleri tanımıyordu; artık tanıyor.

## Sınırlar
- **Örneklem:** Her kademe için tek soru ve tek koşu var. Kademeler farklı sorularla çalıştı; bu yüzden aralarındaki maliyet farkı yalnızca kademeden gelmiyor.
- **Ek tur:** Ölçülmedi; rakamlar tahmindir.
- **Paralel koşu:** Üç koşu aynı anda çalıştı. Bu, MCP'nin zaman aşımlarını artırmış olabilir.
- **Ortam:** Worker'ın kendisi değil, ona benzetilmiş bir CLI oturumu kullanıldı. Dolar rakamları liste fiyatıyla hesaplanmış eşdeğer maliyettir.
