# Maliyet ölçümü: Hızlı kurul, 0.7.7 (2026-12-05)

**Amaç:** Bir kurul koşusunun dolar maliyetini rol rol ölçmek ve buradan Dengeli ve Tam kurul için kaba bir hesap çıkarmak.

## Yöntem
- **Skill:** `hukuk-kurulu-hizli` 0.7.7, değiştirilmeden çalışma klasörüne kopyalandı.
- **Soru:** Gece testi Q2 (vatandaş, tüketici, arızalı süpürge, yanlış öncül "14 gün geçti"). Aynı soru 0.7.1'de (R2) ve 0.7.4'te (T2) de çalıştırılmıştı.
- **Ortam:** The Gate worker'ına benzetildi. Ayrı ve etkileşimsiz bir Claude Code oturumu açıldı (`claude -p`). Model Opus 5.5, çaba seviyesi yüksek. Yalnızca iki MCP vardı: `turk-hukuku-mevzuat` ve `turk-hukuku-ictihat`. Kullanıcı ayarları ve CLAUDE.md yüklenmedi, Bash kapalıydı, harcama tavanı 25 $'dı. Girdi metni: [ham/istem.md](ham/istem.md).
- **Ölçüm:** Oturumun resmî `total_cost_usd` değeri alındı. Rol dökümü, oturum kayıtlarındaki her API isteğinin `usage` alanından [scripts/maliyet-analiz.py](../../scripts/maliyet-analiz.py) ile çıkarıldı. Betiğin toplamı (12,89 $) oturumun Opus maliyetiyle kuruşu kuruşuna aynı çıktı.
- **Fiyatlar (Opus 5.5, liste fiyatı, 1 milyon token başına):**

  | Kalem | Fiyat |
  |---|---|
  | Giriş | 4 $ |
  | Önbelleğe yazma, 5 dakikalık | 5 $ |
  | Önbelleğe yazma, 1 saatlik | 8 $ |
  | Önbellekten okuma | 0,20 $ |
  | Çıktı | 20 $ |

## Sonuç
- **Toplam: 13,33 $**
  - Opus: 12,89 $
  - Haiku: 0,44 $. Bu, WebFetch'in sayfaları işlerken arka planda kullandığı küçük modelin maliyeti.
- **Süre:** 34 dakika.
- **Ajanlar:** 16 alt ajan, artı 2 devam mesajı (zorunlu düzeltme adımı).
- **Tur:** 1. Son Yorum: UYUMLU, DÜZELTME ŞARTIYLA (5/1/0).
- **Rapor:** Kurulun kendi kaydı: [ham/kurul-kaydi.md](ham/kurul-kaydi.md). Rapor: [ham/rapor.md](ham/rapor.md).

| Rol | Sayı | Ajan başına | Toplam | Not |
|---|---|---|---|---|
| Yürütücü (ana ajan) | 1 | 5,59 $ | 5,59 $ | **En büyük kalem (%42).** Çıktı 2,40 $ (istemleri ve dosyaları yazıyor), 1 saatlik önbellek yazma 2,05 $, okuma 1,13 $ |
| Kör denetçi | 3 | 0,65 $ | 1,96 $ | Ajan başına 19 istek; madde_getir 9, WebFetch 8, arama 6 |
| Araştırmacı | 3 | 0,62 $ | 1,86 $ | Ajan başına 20 istek |
| Kurul Başkanı (düzeltme dahil) | 1 | 0,89 $ | 0,89 $ | |
| Kurul üyesi | 4 | 0,17 $ | 0,69 $ | |
| Yorumcular Başkanı | 1 | 0,68 $ | 0,68 $ | |
| Uzman yorumcu | 2 | 0,23 $ | 0,46 $ | |
| Karşı Tez | 1 | 0,37 $ | 0,37 $ | |
| Kaynak denetçisi (görür) | 1 | 0,37 $ | 0,37 $ | |
| WebFetch (Haiku) | — | — | 0,44 $ | |

Ham döküm: [ham/rol-dokumu.txt](ham/rol-dokumu.txt).

**Alt ajanların 7,30 $'ı nereye gitti:**

| Kalem | Tutar |
|---|---|
| Önbelleğe yazma | 3,44 $ |
| Çıktı (yüzde 30-60'ı düşünme) | 2,33 $ |
| Önbellekten okuma | 1,53 $ |

## Önceki tahminle karşılaştırma: sabit bağlam sorunu bu ortamda yok
29 Kasım'daki eski bir Tam kurul koşusunda her alt ajan yaklaşık 54 bin tokenlık bir bağlamla başlıyordu. Bu bağlamın neredeyse hepsi önbelleğe yeniden yazılıyordu, ajanın asıl istemi ise yalnızca 0,5-2 bin tokendı. O koşu, birçok bağlantının (Gmail, Supabase…) açık olduğu bir masaüstü ortamında yapılmıştı.

Bu ölçümde, worker'a benzeyen sade ortamda durum farklı:
- Her alt ajanın ilk isteğinde ortak kısmın 19 bin tokenı önbellekten okundu (yaklaşık 0,004 $).
- Yalnızca 6-7 bin token yeni yazıldı (yaklaşık 0,03-0,04 $).

Bu yüzden "ajanlara özel hafif tanım" ve "önbelleği ısıtma" önerilerinin The Gate'te getireceği tasarruf, önceki tahminden çok daha küçüktür. Asıl kalem yürütücüdür.

## Dengeli ve Tam kurul için kaba hesap
Her rolün ölçülen birim maliyeti, kademedeki rol sayısıyla çarpıldı. Ölçülmeyen parçalar için şu varsayımlar kullanıldı:
- **Tartışma cevabı:** Hızlı'da tartışma turu yok. Cevap başına 0,12 $ varsayıldı (aynı ajana devam mesajı; 9 görüşü okuyup 200 kelime yazıyor).
- **Kaynağı gören denetçiler:** Hızlı'da yalnızca bir tane vardı. Bu yüzden 0,37 $ ile kör denetçinin 0,65 $'ı arasında, 0,45 $ alındı.
- **Başkanlar:** Kurul Başkanı ve Yorumcular Başkanı daha çok metin okudukları için büyük kademelerde biraz pahalı varsayıldı.
- **Yürütücü:** Maliyeti ajan sayısıyla büyüyor. İki noktadan kaba bir doğru çizildi: bu ölçüm (16 ajan, 5,6 $) ve 29 Kasım koşusu (53 ajan, 13,1 $). Bu, hesabın en belirsiz parçası.

| | Hızlı | Dengeli | Tam |
|---|---|---|---|
| İlk tur | **13,3 $ (ölçüldü)** | ≈23 $ (18-30) | ≈30 $ (24-39) |
| Her ek tur | ≈7 $ | ≈11 $ | ≈15 $ |
| 2 turluk koşu | ≈20 $ | ≈34 $ | ≈45 $ |

Belirsizlik payı sorunun kendisinden de gelir. Uzun kararlar ve çok sayıda kaynak gerektiren bir soru maliyeti artırır. Bu ölçüm tek soru ve tek koşudur.

## Bulgular
1. **The Gate'in harcama tavanları tur sınırlarıyla uyuşmuyor.** Worker'daki tavanlar Hızlı 15 $, Dengeli 35 $, Tam 80 $. Hızlı'nın tek turu 13,3 $ tuttu. İkinci tur açılırsa (≈20 $) koşu tavana takılıp yarıda kesilir, oysa skill 3 tura kadar izin veriyor. Dengeli'nin ikinci turu (≈34 $) tavanın sınırında. Tam kurul 4 turdan sonra 80 $'ı aşar, ama skill 10 tura kadar izin veriyor. Ya tavanlar tur sınırına göre yükseltilmeli ya da kurul, tavana yaklaşınca raporu "Uzlaşı sağlanamadı" diye düzgünce kapatmalı.
2. **Yürütücü maliyetin yüzde 42'si.** Bu kalem, istemlerin ve dosyaların ana ajan tarafından yazılmasından (çıktı) ve ana oturumun 1 saatlik, daha pahalı önbellek yazmasından geliyor. Rapor ve Süreç Dosyası'nı yazmak, Kaynak Dosyası'nı birleştirmek gibi işler alt ajanlara verilirse en büyük tasarruf buradan gelir: tahminen yürütücünün maliyeti yüzde 30-45 azalır.
3. **MCP çağrıları arama sınırına sayılmıyor.** Kör denetçilerin arama sınırı 6, ama her biri ortalama 9 madde_getir, 8 WebFetch ve 6 arama yaptı. Okuma araçları sınırın dışında kalıyor. Bu doğruluk için iyi, maliyet için değil. Burada değişiklik önerilmiyor.
4. **The Gate'te kelime sayımı yapılamıyor.** Worker'da Bash yok, bu yüzden skill'in `wc -w` ile yaptığı uzunluk denetimi çalışmadı. Rapor 729 kelime, sınır 600. Önceki ve sonraki koşular bu kelime sınırının ajanlarda da tutmadığını göstermişti.
5. **Kalite:** Rapor yanlış öncülü ilk cümlede düzeltti ("14 gün yalnızca sebepsiz iade süresidir"). Ayrıca TKHK m.10/1 (altı aylık ispat karinesi) ve m.12/1 (iki yıllık zamanaşımı) dayanaklarını birebir alıntıyla verdi. Kör denetçi 15 bir düzeltme istedi; Başkan uyguladı, aynı denetçi onayladı. Bu ölçüm koşusu cevap anahtarıyla puanlanmadı.

## Sınırlar
- Tek soru, tek koşu, tek kademe. Dengeli ve Tam rakamları ölçüm değil, birim maliyetlerden yapılmış kaba hesaptır.
- Koşu Claude aboneliğiyle yapıldı. Dolar rakamları, Claude Code'un liste fiyatıyla hesapladığı eşdeğer maliyettir. The Gate API anahtarıyla aynı fiyatı öder.
- Worker'ın kendisi değil, ona benzetilmiş bir CLI oturumu kullanıldı. Worker'ın ek sistem istemi ("The Gate web hizmeti kuralları") bu koşuda yoktu.
