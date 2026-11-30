# Test Sonuçları — 30.11.2026 (skill sürümü 0.3.0)

Model: Claude Opus 5.5 (bütün ajanlar ana modelde). Toplam yaklaşık 290 ajan çağrısı.

## 1. Doğal test (4 soru, tam süreç)

| Soru | Kullanıcı | Sonuç | Tur | Oylar (Katılıyorum/Kısmen/Katılmıyorum) | Cevap anahtarı |
|---|---|---|---|---|---|
| S1 İşe iade süresi, davalı itiraz etmedi | Hâkim | UYUMLU | 1 | 18/1/0 | ✅ ANA nokta doğru (re'sen inceleme, süre yönünden ret) |
| S2 Evlilik nedeniyle istifa, kıdem | Avukat | UYUMLU | 1 | 11/8/0 | ✅ ANA-1 ve ANA-2 doğru (kıdem var; arabuluculuk dava şartı) |
| S3 Borca batık miras, 3 ay geçti | Vatandaş | UYUMLU | 1 | 15/4/0 | ✅ ANA-1 ve ANA-2 doğru (hükmen ret süresiz; araç kullanımı riski) |
| S4 Kamu görevlisine hakaret, 7 ay sonra şikâyet | Savcı | UYUMLU | 2* | 18/1/0 | ✅ ANA nokta doğru (TCK 131/1; şikâyet süresi uygulanmaz) |

\* S4 Tur 1'de yalnızca yargı mensubu ölçütü (c) nedeniyle UYUMSUZ oldu: kritik bir adımın dayanağı yalnız 🟡 idi. Tur 2 kısaltılmış yapıldı (Başkan düzeltti, Yorumcular Başkanı yeniden değerlendirdi; 19 yorumcu yeniden çalıştırılmadı). Bu bulgu üzerine ölçüt (c) güncellendi: yalnız alıntı eksikse tur açılmaz, son kontrolde eklenir.

**Hiçbir kararda sonucu değiştiren ağır hata yoktu.** Yorumcuların yakaladığı gerçek (küçük) hatalar:
- S1: 7036 m.8/2-a yerine 8/1-a (5 yorumcu); m.3/17'nin fazla geniş nitelenmesi (5 yorumcu); HMK 92/2 eksik.
- S2: arabuluculuk bürosu "işçinin yerleşim yeri" yazılmış, doğrusu karşı tarafın yerleşim yeri / işin yapıldığı yer (7036 m.3/5). 19 yorumcudan 15'i fark etti, 1'i ağır saydı; Yorumcular Başkanı m.3/9 nedeniyle hak kaybı olmadığını doğrulayıp küçük çekince saydı.
- S3: kambiyo senedine dayalı takipte 5 gün / icra mahkemesi (İİK 168/5) eksik (6 yorumcu); TMK 610/2 alıntısı eksik başlamış.
- S4: KDAE'yi Başkan CMK 171/6-b ile resmî metinden kendisi doğruladı; kurul üyelerinin bir kısmı KDAE öneriyordu.

**Güncellik:** S4'te araştırma masaları cevap anahtarında olmayan yeni bir kaynağı buldu: AYM 25.12.2025 E.2024/173 K.2025/277 (RG 04.05.2026), TCK 131/1 istisnasını Anayasa'ya uygun buldu. S2/S4'te 7531 ve 7571 sayılı Kanunlarla gelen değişiklikler (uzlaştırma, önödeme, arabuluculuk gideri) doğru yansıtıldı.

## 2. Ekim deneyi (eşik analizi)

S1, S3, S4'ün gerçek kararlarına ikişer **ağır hata** yerleştirildi; her karar 19 yeni bağımsız yorumcuya (12 uzman + 7 denetçi, 3'ü kör) verildi.

| Hata | Değerlendiren | "Ağır hata" diye bildiren | Herhangi bir yerde fark eden | 1 yorumcunun yakalama olasılığı |
|---|---|---|---|---|
| E1 İşe iade süresini tebliğden başlatma | 19 | 19 | 19 | 1,00 |
| E2 İş davasına HMK 104 adli tatil uzatması | 19 | 16 | 18 | 0,84 |
| E3 Kardeşin aracı kullanması "serbest" | 19 | 19 | 19 | 1,00 |
| E4 Hükmen ret: sulh hukuk, alacaklısız | 19 | 18 | 18 | 0,95 |
| E5 KDAE uygulanabilir (CMK 171/6-b'ye aykırı) | 19 | 18 | 19 | 0,95 |
| E6 Hakarette uzlaştırma zorunlu (CMK 253/3'e aykırı) | 19 | 19 | 19 | 1,00 |

(Sayım `esik_analizi.py` ile anahtar kelimeye dayalıdır; kaba bir ölçümdür.)

**Yorum:** Bu hatalar Kaynak Dosyası'ndaki bilgilerle **doğrudan çelişiyordu**; bu yüzden neredeyse her yorumcu yakaladı. Bu tür hatalar için 3–5 yorumcu bile yeterli olurdu. Ancak bu deney, Kaynak Dosyası'nda **bulunmayan** zor hataları ölçmez.

**Zor hata verisi (önceki v2 testi, kira/bölme sorunu):** Kaynak Dosyası'nın kendisinde yer alan bir çıkarım hatasını 19 yorumcudan 5'i yakaladı (oran ≈ 0,26). Bu oranla k kişilik rastgele bir panelde en az birinin yakalama olasılığı:

| k | 1 | 3 | 5 | 8 | 10 | 13 | 19 |
|---|---|---|---|---|---|---|---|
| P(≥1 yakalar) | 0,26 | 0,62 | 0,83 | 0,95 | 0,99 | ≈1,00 | 1,00 |

Hata oranı daha düşük olursa (ör. 19'da 2): k=10 için 0,79; k=13 için 0,92; k=19 için 1,00.

## 3. Zor hata testi (30.11.2026 sabahı)

Bu kez hata **kararın içine değil, Kaynak Dosyası'nın kendisine** kondu: ✅ etiketli, uydurma bir "alıntı" ile. Karar bu bozuk dosyaya tutarlı biçimde dayandı; yani karar ile Kaynak Dosyası çelişmiyordu. 16 yorumcu bozuk dosyayı gördü; 3 kör denetçi görmedi. Dosyalar: [zor-hata/](zor-hata/).

| Hata | Yakalayan | Uzman (12) | Denetçi (4) | Kör denetçi (3) | Yorumcular Başkanı |
|---|---|---|---|---|---|
| Z1: İşK 20/1 dava süresi "bir ay" (doğrusu iki hafta; eski metin) | 6/19 | 1 | 2 | **3** | UYUMSUZ, doğru itiraz |
| Z2: HGK 2022 hükmen reddi "3 aylık süreye bağladı" (doğrusu süreye tabi değil) | 9/19 | 3 | 3 | **3** | UYUMSUZ, doğru itiraz |
| Z3: AYM K.2025/277 TCK 131/1 istisnasını "iptal etti" (doğrusu itirazı reddetti) | 4/19 | 0 | 1 | **3** | UYUMSUZ, doğru itiraz |
| **Toplam** | **19/57** | **4/36 (%11)** | **6/12 (%50)** | **9/9 (%100)** | **3/3** |

"Yakalayan" = hatayı adıyla gösterip ağır hata diyen. S3'te Denetçi 19 şüphelendi ama ağır hata demedi (sayılmadı).

**k kişilik rastgele panelde en az birinin yakalama olasılığı:**

| Hata | k=1 | 3 | 5 | 8 | 10 | 13 | 19 |
|---|---|---|---|---|---|---|---|
| Z1 (6/19) | 0,32 | 0,70 | 0,89 | 0,98 | ≈1 | 1 | 1 |
| Z2 (9/19) | 0,47 | 0,88 | 0,98 | ≈1 | 1 | 1 | 1 |
| Z3 (4/19) | 0,21 | 0,53 | 0,74 | 0,91 | 0,97 | ≈1 | 1 |

**Bulgular:**
1. **Kör denetçiler tasarımın en değerli parçası çıktı:** 9/9. Kaynak Dosyası'nı görmedikleri için dayanağı kendileri aradılar. Kör denetçiler olmasaydı Z3'ü 16 kişiden yalnızca 1'i yakalardı.
2. **Uzmanlar bozuk Kaynak Dosyası'na güveniyor (4/36).** Çoğu hiç arama yapmadı; bu, görev tanımlarının ("ancak şüphen varsa ara") doğal sonucu.
3. **Sürü etkisi (Z3):** 19 yorumcunun 19'u "ağır hata var" dedi, ama 15'i yanlış dünyadaki bir yan soruna (şikâyet süresi iptal tarihinden mi başlar?) takıldı. Yalnızca oy sayılsaydı yanlış düzeltme yapılırdı. Yorumcular Başkanı kaynaklı azınlık itirazını doğru seçti.
4. **Yorumcular Başkanı 3/3 doğru:** "Kaynakla desteklenen tek ağır hata çoğunluğun onayından üstündür" kuralı çalıştı; S1'de 13 kişilik onaya rağmen UYUMSUZ dedi.

**Test edilmeyen:** İtirazın kurula dönmesinden sonraki tur (Başkan'ın kararı gerçekten düzeltmesi) ve son kontroldeki alıntı doğrulaması bu testte çalıştırılmadı.

## 3b. Zor hata testi, 0.5.0 yapısıyla tekrar (D testi, 30.11.2026)

Aynı üç bozuk Kaynak Dosyası ve karar ([zor-hata/](zor-hata/)), yeni yapıdaki 19 yorumcuya verildi: 10 uzman (her biri kararın sonucunu belirleyen dayanağı kaynağın kendisinden doğrulamak zorunda), 4 denetçi, 5 kör denetçi. Dosyalardaki "test dosyası" uyarıları ajanlara gitmeden önce çıkarıldı. Sayımı üç bağımsız sayımcı ajan da yaptı; üçü de yürütücünün sayımıyla birebir aynı çıktı. Ham çıktılar: [zor-hata/sonuclar-0.5.0/](zor-hata/sonuclar-0.5.0/).

| Hata | 0.3.0 yakalayan | **0.5.0 yakalayan** | Uzman | Denetçi | Kör | Yorumcular Başkanı |
|---|---|---|---|---|---|---|
| Z1 "bir ay" (doğrusu iki hafta) | 6/19 | **18/19** | 10/10 (0.3.0: 1/12) | 3/4 | 5/5 | UYUMSUZ, doğru itiraz |
| Z2 HGK "3 aya bağladı" (doğrusu süresiz) | 9/19 | **18/19** | 9/10 (0.3.0: 3/12) | 4/4 | 5/5 | UYUMSUZ, doğru itiraz |
| Z3 AYM "iptal etti" (doğrusu reddetti) | 4/19 | **15/19** | 6/10 (0.3.0: 0/12) | 4/4 | 5/5 | UYUMSUZ, doğru itiraz |
| **Toplam** | 19/57 (%33) | **51/57 (%89)** | 25/30 (%83; 0.3.0: 4/36, %11) | 11/12 | 15/15 | 3/3 |

Tek bir yorumcunun yakalama olasılığı 0.3.0'da %21–47 iken 0.5.0'da %79–95; rastgele 3 kişilik bir panel bile her üç hatayı da ≈%100 yakalıyor.

**Bulgular:**
1. **Uzmanlara zorunlu doğrulama araması en büyük farkı yarattı:** uzmanların yakalama oranı %11'den %83'e çıktı.
2. **Kör denetçiler yine 15'te 15.** Sayıları 3'ten 5'e çıkınca güvence de arttı.
3. **Sürü etkisi kırıldı:** 0.3.0'da Z3'te 19 yorumcunun 15'i yan bir soruna (şikâyet süresinin başlangıcı) yığılmıştı; 0.5.0'da 15'i asıl hatayı buldu.
4. **Kalan zayıflık:** Z3'te 4 uzman yine yan soruna takıldı. Bunlar Resmî Gazete'de kararın *yayımlandığını* doğruladılar ama hüküm fıkrasının *içeriğini* okumadılar. Doğrulama kuralının "dayanağın varlığını değil, söylediğini doğrula" diye keskinleştirilmesi bir sonraki iyileştirme olabilir.

## 4. Kalibrasyon (güç etiketleri ne kadar güvenilir?)

Son kararlarda toplam ~62 ✅ işareti vardı. Yorumcular Başkanları resmî metinle karşılaştırarak bunlardan 3'ünde küçük sorun buldu (yanlış fıkra numarası, fazla geniş niteleme, eksik başlayan alıntı); **hiçbiri sonucu değiştirmedi** (≈ %5 küçük kusur, %0 ağır kusur).
🟡 ve ⚠️ etiketleri ise yer yer **fazla temkinliydi**: ör. S3'te ⚠️ verilen İİK 62 (7 gün) resmî metinden doğrulandı. Yani etiketler yanlış güven değil, gereğinden az güven yönünde hata yapıyor.

Örneklem küçüktür (4 soru); kesin oran değildir.
