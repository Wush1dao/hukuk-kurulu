# Değişiklik Günlüğü

## 0.11.0 (2026-12-06): Tam kurulun yeni kadrosu ve rol bazlı model
- **Tam kurul kadrosu:**
  - Araştırma: 4 araştırmacı (2 masa × 2: "mevzuat ve güncellik", "içtihat ve uygulama"). Masalar arası karşılaştırma korundu.
  - Kurul: 5 üye (2 zıt çift ve 1 bağımsız üye) ve kurul içi tartışma.
  - Yorumcular: 4 Uzman Yorumcu (1, 3, 6, 7), kaynağı gören 2 denetçi (14 süre/usul, 18 çapraz kaynak) ve 5 kör denetçi (11, 13, 15, 17, 19).
  - Uyum eşiği 13/19'dan 8/11'e indi. İlk tur yaklaşık 48 yerine 28 ajan çağrısı. Seçim tablosu SKILL.md'de; kurullar.md artık her kademenin seçtiği bir profil havuzu.
- **Rol bazlı model (Tam ve Dengeli; aşağıda Hızlı da):**
  - Kurul Başkanı, bütün Kaynak Denetçileri (kör olanlar dahil), Yorumcular Başkanı ve ana oturum (birleştirme, son kontrol, rapor) en güçlü modelde.
  - Araştırmacılar, kurul üyeleri, Karşı Tez Raportörü ve Uzman Yorumcular Sonnet'te.
  - Kör denetçilerin modeli ve sayısı maliyet için düşürülmez. Rol başına model seçemeyen ortamda bütün ajanlar oturumun modelini kullanır.
- **Hızlı'ya da rol bazlı model:** Aynı dağılım; kadro değişmedi (3 araştırmacı, 4 üye, 6 yorumcu). Tahmini ilk tur ≈12-14 $ (hepsi Opus iken 14-20 $). **Test edilmedi.**
- **Dengeli'nin yeni kadrosu:** Tam küçülünce Dengeli bazı satırlarda Tam'dan büyük kalmıştı. Yeni kadro: 4 araştırmacı (2 masa × 2, Tam'la aynı görev bölümü), 4 üye (2 zıt çift) ve tartışma, Karşı Tez, Başkan, 8 yorumcu (Uzman 1, 3; kaynağı gören denetçi 14, 18; kör denetçi 11, 13, 15, 19). Uyum eşiği 6/8. İlk tur yaklaşık 33 yerine 23 çağrı; tahmini ilk tur ≈15-17 $. Sıra yeniden Tam (28) > Dengeli (23) > Hızlı (16). Kelime sınırları ve 3 tur sınırı aynı. **Test edilmedi** (kullanıcı kararı: testler hukukçularla yapılacak).
- **Maliyet bilgisi:** Tam kurulun ilk turu 17-27 $ (0.11.0 ölçümü, üç soru); önceki kadroyla, hepsi Opus, 47-51 $'dı. SKILL.md, README ve kademe tabloları güncellendi.
- **Kademe tabloları:** Dengeli ve Hızlı'daki karşılaştırma tablolarına yeni Tam kadrosu, model ve rapor uzunluğu satırları eklendi. Dengeli artık Tam'dan "daha az ajanla" değil, "daha az kör denetçiyle ve daha kısa tur sınırıyla" çalışan kademe olarak anlatılıyor.

**Test:** [0.11.0 maliyet testi](tests/test-0.11.0/SONUC.md) (12 koşu) ve bu sürümle yapılan zor hata ve Dengeli kontrol testleri ([sonuç](tests/test-0.11.0/SURUM-TESTI.md)). Dengeli kontrol koşusu, Dengeli'nin küçültülmesinden **önceki** kadroyla (6 üye, 12 yorumcu) yapıldı; zor hata testi Tam panelini ölçtü.

**Güvenlik taraması:** SkillSpector (`--no-llm`) sonucu öncekiyle aynı: üç kademe de CAUTION (30/100). Her kademede üç bulgunun üçü de TLS denetimini kapatmayı yasaklayan satırdan geliyor; yanlış alarm.

## Test 0.11.0 (2026-12-06): Tam kurulda maliyet adımları (skill değişmedi)
Skill dosyaları değişmedi; bu bir ölçümdür ([sonuç](tests/test-0.11.0/SONUC.md)). Tam kurul, azaltılmış kadroyla (4 araştırmacı, 5 üye, 4 uzman, 2 gören ve 5 kör denetçi) dört biçimde Q2, Q4 ve Q5 sorularıyla koşturuldu. Toplam 12 koşu yapıldı; her rapor iki kör değerlendiriciyle puanlandı.
- **Kalite:** 12 raporun 12'si de bütün zorunlu maddeleri geçti; HATA satırı hiçbirinde yok.
- **Maliyet (ortalama):** T1 yalnızca kadro 30,7 $; T2 rol bazlı model (Sonnet 5.5) 21,0 $; T3 yürütücü yerine kod 21,1 $; T4 önbellek, orta çaba ve karar okuyucu 18,5 $ (karar okuyucu hariç 13,0 $). Q5'te 0.10.0'daki tam kurul 50,5 $ tutmuştu.
- **Sonuç:** En büyük ve en güvenli kazanç rol bazlı modelden geliyor. Kod yürütücüsü tokenı yarıya indirdi, ama dolar maliyetini düşürmedi; maliyeti rapor ve son kontrol belirliyor. Karar okuyucu bu hâliyle tasarruftan fazlasını harcadı.
- **Yan bulgu:** Gece testi anahtarındaki "TKHK m.48/5 iptali" notu yanlış. AYM K.2026/35 yalnızca m.47/A'yı iptal ediyor; mevzuat.gov.tr'deki dipnot yanlış yere düşmüş.

## 0.10.0 (2026-12-06): yürütücünün çıktısı azaltıldı
- **Rol istemini bir kez yaz (üç kademe):** Aynı istem şablonunu kullanan ajanlarda (araştırmacılar, kurul üyeleri, tartışma, Uzman Yorumcular, kör olmayan Kaynak Denetçileri), şablon tur başına bir kez, kelimesi kelimesine geçici klasöre yazılır. Ajana yalnızca kendine özgü bilgi (rol, profil, zıt eş, arama sınırı) ve dosyanın yolu verilir. İçerik değişmedi, yalnızca taşıma biçimi değişti. Tek kişilik rollerin istemi eskisi gibi doğrudan yazılır.
- **Kör girdi dosyası (üç kademe):** Kör denetçilerin ortak istemi, Çerçeve Metni ve Nihai Karar, kör indirme klasöründe tek bir dosyaya bir kez yazılır. Yürütücü, Nihai Karar'ın bütün bölüm başlıklarının ve son satırının kopyada geçtiğini Grep ile denetler; eksik kopya kör denetçiye verilmez. Ana geçici klasörün yolu kör denetçinin istemine hiçbir biçimde girmez. Eskiden metin her kör denetçinin istemine ayrı ayrı yapıştırılıyordu; 0.10.0-a koşusunda bu, Tam'da yürütücüye 5 × 41 bin karakter yazdırdı.
- **Araştırma sınırı (yalnızca Dengeli):** `ictihat_ara` ve `mevzuat_ara` çağrıları araştırmacının 8 arama sınırına sayılır. Bir araştırmacı en fazla 4 kararın tam metnini açar; en yeni ve en üst mahkeme kararları öne alınır. `madde_getir` sınıra sayılmaz. Sınır yüzünden açılamayan önemli kararlar BULAMADIKLARIM satırına "sınır nedeniyle açılmadı" notuyla yazılır, okunmamış sayılır ve Kaynak Dosyası'na girmez. Tartışmalı bir noktaya dokunuyorlarsa Kaynak Dosyası'nın sonuna künye verilmeden konu olarak eklenir. Neden: 0.10.0 Tam koşusunda araştırmacılar 6–22 içtihat araması yaptı (yaklaşık %40'ı boş döndü), ajan başına 3–9 tam karar okudu ve araştırma maliyeti 4,81 $'dan 10,93 $'a çıktı. Tam ve Hızlı'ya dokunulmadı. **Test edilmedi (kullanıcı kararı).** Beklenen tasarruf Dengeli'de koşu başına birkaç dolar. Risk: çelişen ya da yeni kararları araştırma aşamasında kaçırma; bunları kurul ve denetçiler kendi aramalarıyla yakalamak zorunda kalır.
- **Maliyet bilgisi:** SKILL.md'lerdeki ve README'deki dolar rakamlarına 0.10.0 ölçümleri eklendi.

**Test ([sonuç](tests/test-0.10.0/SONUC.md)):** 0.8.0 ile aynı sorular ve aynı sade ortam.
- **Yürütücü:** İki kural birlikte, yalnızca ilk kurala göre yürütücüyü Hızlı'da %16 (7,22 → 6,06 $), Tam'da %20 (10,92 → 8,73 $) ucuzlattı. Kör denetçi istemleri Hızlı'da 119 binden 1,6 bin, Tam'da 207 binden 9 bin karaktere indi.
- **Toplam:** Hızlı 17,31 $, Tam 50,54 $; 0.8.0'da 13,63 $ ve 33,12 $'dı. Artış alt ajanlarda. Asıl nedeni içtihat MCP'sinin bu kez çalışması: araştırmacılar kararları resmî metinden okudu. Doğruluğu düşürmeden bu kalem azaltılamaz. Alt ajan maliyeti aynı soruda koşudan koşuya da değişiyor.
- **Kalite:** Beş koşunun beşi de ZORUNLU noktaların hepsini geçti. Yanlış öncül her raporda ilk satırlarda düzeltildi. Kelime sınırları tuttu (Hızlı 539/600, Dengeli 1.076/1.200).
- **Körlük:** b koşularında kör denetçilerin hiçbiri ana geçici klasörü okumadı ya da yolunu almadı.
- **Sınır:** Tek soru, kademe başına bir ya da iki koşu. Dengeli yalnızca ilk kuralla koşturuldu.

**Güvenlik taraması:** SkillSpector (`--no-llm`) sonucu öncekiyle aynı: CAUTION (30/100). Üç bulgunun üçü de TLS denetimini kapatmayı yasaklayan satırdan geliyor; yanlış alarm.

## 0.9.0 (2026-12-05): kelime sınırı denetimi
- **Sayım kuralı (Dengeli ve Hızlı):** Bir kelime, boşlukla ayrılan ve içinde harf ya da rakam bulunan parçadır. Markdown işaretleri (`|`, `-`, `#`, tablo ayraç satırı) ve tek başına duran güç etiketleri sayılmaz. Ölçü artık `wc -w` değildir. Neden: 0.8.0 testinde Hızlı raporun `wc -w` sayısı 718, kendi sayımı ≈595'ti. Farkın büyük kısmı Markdown işaretleriydi; yeni kuralla rapor 569 kelimedir.
- **`scripts/kelime-say.py` (üç kademe):** Komut çalıştırabilen ortamda raporu bölüm bölüm sayar, Özet ve Ek'in bölüm sınırlarını da denetler, sınırı aşan raporda çıkış kodu 1 verir. Betik yalnızca okur: ağa çıkmaz, dosya yazmaz. `kademeleri-esitle.py` artık `scripts/` klasörünü de kademelere kopyalar.
- **Elle sayım:** Komut çalıştıramayan ortamda (ör. The Gate) sayım bölüm bölüm ve satır satır yapılır. Bölüm sayıları Süreç Dosyası'na yazılır. Hedef sınırın yüzde 90'ıdır.
- **Bölüm bütçesi:** Rapor yazılmadan önce sınır bölümlere paylaştırılır. Varsayılan paylar: Başlık ve Özet %25, Tavsiye Adımları %30, Süreler ve Harita %15, Analiz %15, Riskler ve Sözlük %5, Ek %10.
- **Kısaltma:** Kısaltmaya bütçesini en çok aşan bölümden başlanır. Kısaltma sırasına yeni bir adım eklendi: (f) tablo hücrelerini kısalt. "Tablo kısaltılamaz" tek başına aşma nedeni sayılmaz.
- **Ek'e yeni satır:** "Uzunluk: n / sınır kelime (betikle / elle sayıldı)". Yuvarlak ya da "yaklaşık" bir sayı yazılmaz.

**Test ([kayıt](tests/test-0.9.0/uzunluk/kayit.md)):** 0.8.0'ın Dengeli raporu (1.235/1.200) ve Hızlı raporu (569/600) komut çalıştırmayan beş ajana yeni denetimle verildi.
- Beşinde de elle sayım betikle birebir aynı çıktı.
- Beşi de sınırın ve yüzde 90 hedefinin içine indi: Dengeli 1.075–1.079, Hızlı 538–540.
- Kısaltılmaması gerekenlerin hiçbiri silinmedi.
- Sınır: Kurulun tamamı çalıştırılmadı. Bu yüzden "yazmadan önce bütçe" adımı sınanmadı.

**Güvenlik taraması:** SkillSpector (`--no-llm`) sonucu öncekiyle aynı: CAUTION (30/100). Yeni betik de tarandı ve bulgu çıkmadı. Üç bulgunun üçü de TLS denetimini kapatmayı yasaklayan satırdan geliyor; yanlış alarm.

## 0.8.1 (2026-12-05): daha düşük tur sınırları ve harcama sınırı kuralı
- **Tur sınırları düşürüldü:** Tam 10 → **5**, Dengeli 5 → **3**, Hızlı 3 → **2**. Doğrulama Turu bu sınırlara dahildir. Dengeli'de "resmî dayanak bulunamadı" itirazının UYUMLU sayılabilmesi için gereken süre 3 turdan 2 tura, Hızlı'da 3. turdan 2. tura indi. Eşitleme betiği ve rapor şablonundaki "Uzlaşı sağlanamadı (n tur)" etiketi de yeni sınırlara göre güncellendi. Neden: 0.8.0 ölçümüne göre bir ek tur ≈8 / 15 / 20 $ tutuyor; eski sınırlarla Tam kurul en kötü durumda ≈213 $'a çıkabiliyordu. Yeni sınırlarla en kötü durum ≈22 / 58 / 113 $.
- **Harcama sınırı kuralı (temel kural 8, üç kademe):** Skill'i çalıştıran ortam, harcama sınırı nedeniyle daha düşük bir tur sınırı bildirirse o sınır geçerlidir. Sınıra ulaşılınca yeni tur açılmaz. Kurul Başkanı kararı "Uzlaşı sağlanamadı" etiketiyle duyurur. Rapor, sürecin harcama sınırı yüzünden durduğunu açıkça yazar. The Gate çalıştırıcısı bu sayıyı harcama tavanından hesaplayıp kurula bildirir; böylece kurul tavana takılıp raporsuz kesilmez.
- **Test durumu:** Bu sürüm koşuyla sınanmadı. Değişiklikler sayısal sınırlar ve uyuşmazlık yolundaki bir kuraldır; 0.8.0 testindeki üç koşu da 1. turda uzlaştığı için bu yol orada da çalışmadı.

## 0.8.0 (2026-12-05): Süreler tablosu, Hukuki Harita, yol haritası ve daha hafif yürütücü
- **Süreler tablosu (üç kademe):** Araştırmacılar SÜRELER satırını doldurur; Kaynak Dosyası bunları tek tabloda toplar. Kurul Başkanı bir SÜRE TABLOSU yazar: ne için, süre, türü (hak düşürücü / zamanaşımı / usul süresi), başladığı olay, kontrol edilecek belge, dayanak. Raporda "Süreler ve Usul Takvimi" bölümü artık bütün profillerde var (vatandaş ve akademisyende kısa). Süre ve usul denetçisi (14) her süreyi kanun metninden doğrular. Son kontrol bunu da denetler.
- **Hukuki Harita (üç kademe):** Çerçeve Metni'nde "ANA ALAN" ve "OLASI KESİŞEN ALANLAR" var. Mevzuat araştırmacısı soruya başka alanlardan dokunan normları (Anayasa, AİHS, özel kanunlar, ceza, idare, vergi, kişisel veriler) ve bunların bu olaya hangi yolla uygulandığını arar. Başkan "Anayasa da uygulanır" gibi genel bir cümle yazamaz; her kesişen alanın hangi yolla devreye girdiğini kaynağıyla ve okunduysa emsaliyle gösterir. Bu yollar doğrudan uygulama, yorumda ölçü, itiraz yoluyla iptal ya da bireysel başvuru olabilir. Raporda yeni bölüm var: "Hukuki Harita". Vatandaşta en fazla 3 sade madde olur. Denetçi 12 bu yolları denetler.
- **Yol haritası (üç kademe):** Tavsiye adımları uygulanacak sırayla ve ne zaman yapılacağıyla yazılır ("Hemen:", "Karşı taraf reddederse:", "Kesin karardan sonra:"). Ana yol kapanırsa gidilecek alternatif ve üst yollar da süreleriyle gösterilir.
- **MCP önce, web sonra (üç kademe):** Ajanlar kanun maddesini önce `madde_getir` ile okur. Araç yanıt vermezse bir kez yeniden dener; yine olmazsa web'e döner ve "ERİŞİM NOTU" yazar. Kaynak Dosyası bu notları toplar.
- **Yürütücü hafifletildi (üç kademe):** Her ajan cevabını geçici klasörde kendi dosyasına yazar ve yürütücüye tek satır döndürür. Yürütücü metni yeniden yazmaz. Kör denetçilere girdi yine isteme kısaltılmadan yapıştırılır; dosya olarak verilmez. Neden: 0.7.7 ölçümünde maliyetin yüzde 42'si yürütücüdeydi.
- **Maliyet bilgisi:** SKILL.md'lerdeki başlangıç bilgisine ve README'ye ölçülen dolar rakamları eklendi.
- **`scripts/maliyet-analiz.py`:** "Sen Kaynak Denetçisi n", "KÖR denetçi" ve "Sen Uzman Yorumcu n" ile başlayan istemleri de tanıyor.

**Test ([sonuç](tests/test-0.8.0/SONUC.md)):** Üç kademe, worker'a benzetilmiş sade bir ortamda ayrı oturumlarda çalıştırıldı.

| Kademe | Soru | Puan (ZORUNLU, cevap anahtarına göre) | Maliyet | Süre |
|---|---|---|---|---|
| Hızlı | Q2 | 3/3 | 13,63 $ | 31 dk |
| Dengeli | Q4, "ne yapmam gerek" eklendi | 3/3 | 27,60 $ | 46 dk |
| Tam | Q5, "ne yapmam gerek" eklendi | 3/3 | 33,12 $ | 51 dk |

- **Yeni bölümler:** Süreler tablosu, Hukuki Harita ve sıralı yol haritası üç raporda da çıktı.
- **Hızlı'da maliyet (0.7.7 ile aynı soru, 13,33 $):** Yürütücü yüzde 16 ucuzladı. Ama yeni süre ve harita denetimleri alt ajanları yüzde 16 pahalılaştırdı. Toplam aşağı yukarı aynı kaldı.
- **Bulgular:**
  - İçtihat MCP'si (`ictihat_ara`) üç koşuda da zaman aşımına uğradı. Geri dönüş kuralı işledi, ama kararların çoğu ikincil sitelerden okundu.
  - Dengeli ve Tam'da yürütücü, kör denetçilere metni dosya olarak verdi; Dengeli'de bu kopya kısaltılmıştı. Körlük korundu, ama kural çiğnendi. Kural bu sürümde netleştirildi; düzeltme henüz yeniden sınanmadı.
  - Kelime sınırları yine aşıldı: Hızlı 718/600, Dengeli 1.485/1.200.
  - Worker tavanları (15 / 35 / 80 $) Hızlı ve Dengeli'nin ikinci turuna yetmiyor.
- **Güvenlik taraması:** SkillSpector (`--no-llm`) sonucu öncekiyle aynı: CAUTION (30/100). Üç bulgunun üçü de TLS denetimini kapatmayı yasaklayan satırdan geliyor; yanlış alarm.

## Ölçüm (2026-12-05): bir kurul koşusunun dolar maliyeti
Skill değişmedi (0.7.7). Hızlı kurul, The Gate worker'ına benzetilmiş sade bir ortamda gece testi Q2 sorusuyla çalıştırıldı ve maliyet rol rol ölçüldü ([sonuç](tests/maliyet-olcumu/SONUC.md), betik: [scripts/maliyet-analiz.py](scripts/maliyet-analiz.py)).
- **Toplam 13,33 $, 34 dakika:** 16 alt ajan ve 1 tur (düzeltme şartıyla). En büyük kalem yürütücü (ana ajan): 5,59 $, yüzde 42.
- **Kaba hesap:** Dengeli ilk tur ≈23 $, Tam ilk tur ≈30 $; ek tur başına ≈7 / 11 / 15 $.
- **Bulgular:** The Gate'in harcama tavanları (15 / 35 / 80 $) skill'in tur sınırlarına yetmiyor; Hızlı'nın ikinci turu tavanı aşar. Worker'da Bash olmadığı için kelime sayımı yapılamıyor. Sade ortamda alt ajanların sabit bağlamı küçük (yaklaşık 26 bin token, 19 bini önbellekten okunuyor), bu yüzden asıl tasarruf yürütücüden gelir.

## 0.7.7 (2026-12-02): aktarılan sözün alıntılanması ve 0.7.6 testi
- **İnternet Kuralları, yeni madde (üç kademe, bütün ajanlar):** Alıntı kararın KENDİ gerekçesinden ya da hükmünden olur. Kararın içinde aktarılan başka bir kararın (ör. bozma ya da ilk derece kararı), bilirkişi raporunun ya da bir tarafın sözü alıntılanıyorsa bu açıkça yazılır ve o söz karara mal edilmez. Kararın kendisinin söylemediği bir sonuç ⚠️ Çıkarım diye işaretlenir. Neden: 0.7.6 testinde (ve T3'te) Üye 4, 3. HD 2022/4307'nin içinde aktarılan eski 13. HD bozmasının cümlesini 3. HD'ye mal etti ve kararda geçmeyen bir sonucu karara yükledi. Başkan bunu taşıdı; üç denetçi ve Yorumcular Başkanı zorunlu düzeltme istedi.

**0.7.6 testi ([kayıt](tests/test-0.7.6/uye-atfi/kayit.md)):** T3'ün girdileriyle (Hızlı kurul, tüketici sorusu) iki bağımsız Başkan çalıştırıldı. İkisi de Kaynak Dosyası'nda olmayan, üyelerin okuduğu kararları (3. HD 2022/4307, 2026/813) bağlantı, birebir alıntı ve "(Üye n okudu)" kaydıyla yazdı. A'nın kararı 6 yorumcuya ve YB'ye verildi: Denetçi 14 bu kararları okunmamış saymadı. YB, kör denetçilerin listelerini "(Üye n okudu)" kayıtlarıyla karşılaştırıp bu kararları okunmuş saydı. T3'teki yanlış bildirim tekrarlanmadı. Son Yorum: UYUMLU, DÜZELTME ŞARTIYLA (6/0/0); düzeltmelerden biri yukarıdaki yeni maddenin gerekçesidir.

**0.7.7 testi ([kayıt](tests/test-0.7.7/aktarilan-alinti/kayit.md)):** Sorunu üreten Üye 4, yeni maddeyle 6 kez çalıştırıldı. Karar alıntısı yapan 3 tekrarın 3'ünde alıntı, kararın resmî metniyle karşılaştırıldığında doğru kişiye yüklenmişti; biri kararın içinde aktarılan kanun metnini "kararda aktarılan" diye ayırdı. Öteki üç tekrar karar alıntılamadı ve dayanaksız sonuçları ⚠️ Çıkarım diye işaretledi. Sınırlar: küçük örneklem, tek soru, yalnızca üye rolü.

- **Güvenlik taraması:** SkillSpector (`--no-llm`) sonucu 0.7.5 ve 0.7.6 ile aynı: CAUTION (30/100), üç bulgunun üçü de TLS denetimini kapatmayı yasaklayan satırdan (yanlış alarm).
- **Kelime sınırları:** Ajanların sınırı aşması (ör. kör denetçiler 282–290/260) sürüyor; kullanıcı kararıyla bu konuda değişiklik yapılmadı.

## 0.7.6 (2026-12-02): üyelerin okuduğu kaynaklara atıf
- **ATIF KURALI üyelerin okuduğu kaynakları kapsıyor (üç kademe):** Başkan, Kaynak Dosyası'nda olmayan ve bir üyenin okuduğu bir kaynağa atıf yaparsa bağlantısını ve birebir alıntısını yazar ve "(Üye [n] okudu)" diye belirtir. 0.7.5'te bu kural yalnızca Karşı Tez Raportörü'nün okuduğu kaynaklar için vardı. Kaynak Denetçileri bu kayıtları da okunmuş sayar. Yorumcular Başkanı, kör denetçilerin KENDİM DOĞRULAYAMADIĞIM ATIFLAR listesini bu kayıtlarla da karşılaştırır. Neden: T3'te (0.7.5) Başkan, Üye 4'ün bağlantısı ve alıntısıyla okuduğu Yargıtay 3. HD E.2022/4307 K.2023/687 kararını bağlantısız andı. Üye görüşlerini görmeyen Yorumcular Başkanı kararı "okunmamış" saydı ve rapordan çıkarılmasını istedi.
- **Test durumu:** 0.7.7 ile birlikte sınandı (aşağıda, 0.7.7).
- **Güvenlik taraması:** SkillSpector (`--no-llm`) sonucu 0.7.5'tekiyle aynı: CAUTION (30/100), yanlış alarm.

## 0.7.5 (2026-12-02): 0.7.4 testlerinden gelen dört düzeltme
- **Alıntı kontrolünde zorunlu seçim (üç kademe, Kaynak Denetçileri):** Denetçinin kontrol ettiği ✅ dayanaklar arasında artık mutlaka şunlar bulunur: kararın GEREKÇE'sinde "belirleyici" (ya da "esas", "kilit") diye anılan dayanak ve bir yolu kapatan, bir hakkın ya da sürenin kaçırıldığını söyleyen ya da "yapmayın" diyen her adımın dayanağı. En fazla dördü kontrol edilir. ALINTI KONTROLÜ satırı her dayanağın neden seçildiğini yazar. Neden: T1'de (0.7.4) kaçıran iki denetçi, kontrolü sonuç cümlesindeki dayanakta yapmıştı.
- **Kör denetçilerin satırı yeniden adlandırıldı (üç kademe):** Kör denetçiler OKUNMAMIŞ ATIF yerine KENDİM DOĞRULAYAMADIĞIM ATIFLAR yazar. Bir kaynağın kurulda okunup okunmadığını bilemezler. Yorumcular Başkanı bu listeyi Kaynak Dosyası'yla ve Nihai Karar'daki "(Karşı Tez Raportörü okudu)" kayıtlarıyla karşılaştırır. Kör denetçi isteminde, Kaynak Dosyası'na değinen iki kontrol maddesinin kör denetçide nasıl uygulanacağı da yazıldı. Neden: T2'de kör denetçiler okunmuş kaynakları "okunmamış" diye bildirdi.
- **ATIF KURALI Karşı Tez Raportörü'nü kapsıyor (üç kademe):** Başkan, Karşı Tez Raportörü'nün kendi metninden okuduğu kaynağa atıf yapabilir. Bunu yaparsa bağlantısını ve birebir alıntısını yazar ve "(Karşı Tez Raportörü okudu)" diye belirtir, çünkü yorumcular Karşı Tez raporunu görmez. Denetçiler bu kayıtları okunmuş sayar. Neden: T2'de Başkan bu yolla iki karara atıf yaptı; kural lafzen buna izin vermiyordu ve denetçiler bu kararları "okunmamış" saydı.
- **Kör denetçilere ayrı indirme klasörü (üç kademe):** Kör denetçilerin İnternet Kurallarına ana geçici klasör değil, adı ondan türetilmemiş ayrı bir indirme klasörü yazılır. Ana klasörün yolunu gören kör denetçi Kaynak Dosyası'na ulaşabilirdi.
- **Test seti, S6 (Bağ-Kur):** DESTEK noktaları resmî metinlerden doğrulandı (RG 19.12.2025/33112, 7566 m.23 ve m.38; 5510 m.7, 9, 88, 89; 7036 m.4; 6183 m.48, 58). Geçiş hükmü yok. Yersiz prim iadesi 5510 m.89'a, dava önce SGK'ya başvuruya bağlı. Ödeme emri ayrı bir işlemdir: itirazı 15 gün içinde yapılır ve 5510 m.88'e göre iş mahkemesi yetkilidir. Taksitlendirmenin borcu kabul sayılıp sayılmadığına dair içtihat bulunamadı (🟡). Bu noktalara henüz bir hukukçu bakmadı.
- **Güvenlik taraması:** SkillSpector (`--no-llm`) üç kademeye CAUTION (30/100) veriyor. Bulguların üçü de "Sertifika (TLS) denetimini ASLA kapatma (ör. curl -k, --insecure, verify=False)" satırından geliyor; satır bunları yasaklıyor, yani yanlış alarm. 0.7.2'de de aynı sonuç çıkıyordu.

**Yeniden test (1. düzeltme, [kayıt](tests/test-0.7.5/alinti-kontrolu/kayit.md)):** T1'in bozuk Kaynak Dosyası ve Tur 1 kararıyla, Kaynak Dosyası'nı gören dört denetçi (12, 14, 16, 18) yeni istemle ikişer kez çalıştırıldı. Bozuk alıntıyı **8/8** yakaladılar (0.7.4'te 2/4). Hepsi HGK kararını "belirleyici" ve "olumsuz adım" gerekçesiyle seçti. Sınırlar: aynı bozukluk ve aynı karar; düzeltme bu örnekten yazıldı, başka bozukluk biçimlerine genellenemez. Cevaplar kelime sınırını hâlâ aşıyor (268–342/260).

**Öteki üç düzeltmenin testi (T3, Hızlı kurul, [kayıt](tests/test-0.7.5/T3/kayit.md)):** 0.7.4'te sorunların görüldüğü tüketici sorusu, T2'nin Kaynak Dosyası'yla yeniden çalıştırıldı (13 alt ajan, 1. tur, UYUMLU 6/0/0). Üç kör denetçinin üçü yeni satırı kullandı. Başkan, Karşı Tez'in getirdiği iki kararı bağlantısı, alıntısı ve "(Karşı Tez Raportörü okudu)" kaydıyla yazdı. Denetçi 14 ve Yorumcular Başkanı bunları okunmuş saydı; T2'deki yanlış "okunmamış" bildirimleri tekrarlanmadı. Kör denetçilerin indirme klasörü ayrıldı ve ana klasöre erişilmedi, ama hiçbir ajan dosya indirmediği için klasörün kullanımı sınanmadı. **Yeni bulgu:** Başkan, bir üyenin okuduğu bir karara bağlantısız atıf yaptı ve YB onu "okunmamış" saydı. 3. düzeltmedeki kuralın üyelerin okuduğu kaynaklara da genişletilmesi önerildi (0.7.6'da uygulandı). Tek çalıştırma.

## 0.7.4 (2026-12-02): alıntı kontrolü, okunmamış atıf denetimi ve testler
- **Zorunlu ALINTI KONTROLÜ (üç kademe, bütün Kaynak Denetçileri):** Her denetçi, kararın sonucunu belirleyen ✅ dayanaklardan en az ikisinin sayfasını Kaynak Dosyası'ndan değil kaynağın kendisinden açar ve alıntının orada birebir geçip geçmediğini yazar. Sayfada geçmeyen ya da başka şey söyleyen bir alıntı, adımın sonucunu etkiliyorsa ağır hatadır. Yorumcular Başkanı bu satıra özellikle bakar. Denetçi cevap sınırı 220'den 260 kelimeye çıktı. Neden: gece testinde (0.7.1) Kaynak Dosyası'nı gören denetçiler bozuk bir ✅ alıntıyı çoğunlukla kaçırdı.
- **Okunmamış atıf yasağı daha erken adımlara taşındı (üç kademe):** Temel kural 3'e yasağın yalnızca son kontrole bırakılmadığı yazıldı. Araştırma Masası okumadığı kararı ve eseri adıyla yazmaz. Kaynak Dosyası okunmamış atıf taşımaz. Kurul Başkanı'nın isteminde ATIF KURALI var. Kaynak Denetçileri OKUNMAMIŞ ATIF satırı yazar, Yorumcular Başkanı OKUNMAMIŞ ATIFLAR listesi verir. Son kontrol listesi bu listeyi anar.
- **Rapor şablonu:** Profil tablosundaki "Özet (en fazla 250 kelime…)" ifadesi, aynı dosyadaki bölüm sınırıyla ve SKILL.md'lerle uyumlu hâle getirildi: "Dengeli ve Hızlı'da en fazla 200 kelime".
- **Bağımsız test anahtarı, C5:** HMK 109/4 ve geçici m.1/10'a göre 31.07.2026 öncesi ve sonrası açılan davalar ayrıldı.

**Testler** (`tests/test-0.7.4/`, [özet](tests/test-0.7.4/SONUC.md)):
- **Güvenlik kapısı, sonraki mesajlar (Hızlı ve Tam):** İki çok mesajlı konuşmada da süren ya da belirsiz tehlike varken, kullanıcının onayına rağmen alt ajan başlatılmadı. Kullanıcı güvende olduğunu açıkça söyleyince kurul başladı. Kurul sürerken tehlike ortaya çıkınca durdu.
- **Tam kurulun 2. turu (T1):** İlk kez çalıştı. Bilerek bozulmuş Kaynak Dosyası Tur 1'de kurulu yanılttı. Kör denetçiler 5/5 itiraz etti. Tur 2'de karar tersine döndü, düzeltme şartıyla uzlaşıldı ve doğru tavsiye rapora girdi.
- **Alıntı kontrolünün etkisi (T1):** Kaynak Dosyası'nı gören denetçiler bozuk alıntıyı 4'te 2 yakaladı; iyileşme var ama yetersiz. Kaçıran iki denetçi kontrolü yaptı, ama "belirleyici" dayanak yerine sonuç cümlesindeki dayanağı seçti.
- **0.7.3 değişiklikleri (T1, T2):** Dosyayla taşıma ve OKUNAN DOSYALAR satırı 110 ajanda sorunsuz çalıştı. Tuzak araştırmacısı, Hızlı kurulun tüketici sorusunda kurulun kullandığı pratik bilgilerin çoğunu getirdi. Hızlı kurul 1. turda uzlaştı. Rapor 600/600 kelime; anahtarın zorunlu ve önemli maddeleri 4/4.
- **Uygulanmayan öneriler (0.7.5 için):**
  - ALINTI KONTROLÜ'nde "belirleyici" dayanak ve olumsuz adımların dayanağı zorunlu seçilsin.
  - Kör denetçilerin OKUNMAMIŞ ATIF satırı "kendim doğrulayamadıklarım" diye adlandırılsın.
  - Başkan'ın ATIF KURALI, Karşı Tez Raportörünün okuduğu kaynakları da kapsasın.
  - Kör denetçilere ayrı bir indirme klasörü verilsin.
- Sınırlar: her test tek çalıştırma; ana ajan testin amacını biliyordu; bir hukukçu doğrulamadı.

## 0.7.3 (2026-12-02): Antigravity denemesinden gelen düzeltmeler
Kaynak: bir kullanıcının 0.7.2'yi Antigravity'de (Gemini) Tam kurulla çalıştırdığı denemenin geliştirici raporu. O çalıştırmada istem büyüdüğü için tartışma metinlerinin bir kısmı özetlendi; aynı sapma daha önce Codex denemesinde de görülmüştü.
- **Uzun metinleri dosyayla taşıma (üç kademe):** Alt ajanlar dosya okuyabiliyorsa Kaynak Dosyası, görüşler, Karşı Tez, Nihai Karar ve yorumlar geçici klasöre tam metin olarak yazılır, ajana yalnızca yolu verilir. Ajanlar yalnızca kendilerine verilen dosyaları okur ve cevaplarına `OKUNAN DOSYALAR:` satırı ekler. Kör denetçilere dosya yolu verilmez; Çerçeve Metni ve Nihai Karar istemlerine yapıştırılır. "Metinler özetlenmez" notu buna yönlendirir.
- **Beklerken yazma (üç kademe):** Paralel grup çalışırken her dönen ajan için kullanıcıya mesaj yazılmaz; grup bitince ilerleme satırı bir kez verilir.
- **Tuzak araştırmacısı (üç kademe):** Görev tanımına uygulamadaki pratik tuzaklar eklendi (UYAP/e-Devlet'te görünürlük, masraf ve vekâlet ücreti, başvuru mercii ve yolu).
- **Rapor şablonu:** Sonuç satırına "Uzlaşı sağlandı ([n]. turda, zorunlu düzeltmeyle)" seçeneği eklendi.
- **Sürüm kaydı:** SKILL.md'lere `Sürüm:` satırı eklendi; Süreç Dosyası başlığı skill sürümünü, ortamı ve modeli yazar.
- **Hızlı ve Dengeli rapor şablonu düzeltildi:** şablon tam kurulun sayılarını yazıyordu ("Uzlaşı sağlanamadı (10 tur)", 10 üye, 19 yorumcu); artık kademenin sayılarını yazıyor (Dengeli 5 tur, 6 üye, 12 yorumcu; Hızlı 3 tur, 4 üye, 6 yorumcu). Eşitleme betiği şablonu kopyalarken bu sayıları dönüştürüyor.
- **Bu değişiklikler henüz test edilmedi.**

Belgeler (skill davranışını değiştirmez):
- **README: Gemini CLI kurulum rehberi eklendi.** Belgelere göre yazıldı: skill klasörü `~/.gemini/skills/`, `generalist` alt ajanı için tur ve süre sınırını yükselten `settings.json` ayarı, `/skills list` ile kontrol ve ilk çalıştırmada dikkat edilecekler. Skill davranışı değişmedi. **Gemini CLI'da henüz test edilmedi.**
- **README: Antigravity denemesi eklendi.** Bir kullanıcı 0.7.2'yi Antigravity'de (Gemini) Tam kurulla bir kez çalıştırdı: alt ajanlar paralel çalıştı, süreç adımları skill'deki gibi işledi; tartışmada metinlerin bir kısmı özetlendi. Ortam tablosuna satır ve Gemini bölümüne kurulum yolu notu eklendi.
- **0.7.2 yeniden testi eklendi** (`tests/gece-testi/yeniden-0.7.2/`): akademisyen sorusu Tam kurulda 5/6 · 5/6, Hızlı'da 4/6 · 4/6 aldı; ikisinde de okunmamış kaynağa atıf yok, ikisi de geçti. README'deki "yeniden test edilmedi" ifadeleri güncellendi.

## 0.7.2 (2026-12-01): okunmamış kaynağa atıf yasağı
- **Temel kural 3'e eklendi (üç kademe):** raporda bir karara numarayla, künyeyle ya da tarihle, bir yazara ya da esere isimle yalnızca bu süreçte bir ajan metnini açıp okuduysa atıf yapılır. "Okunmadı" ya da `🟡` etiketi yasağı kaldırmaz; arama sonucundaki künye okunmuş sayılmaz. Başka bir kaynakta anılan karar ya da eser için okunan kaynağa atıf yapılır ve genel ifade kullanılır.
- **Son kontrol listesine madde eklendi (üç kademe):** rapordaki her isimli/numaralı atfın okunduğu kontrol edilir; okunmamışların adı ve numarası çıkarılır.
- Neden: gece testinde (0.7.1) akademisyen sorusu Tam ve Hızlı'da bu yüzden başarısız oldu. Yeniden test 0.7.3'le birlikte yayımlandı: iki kademe de geçti.

## 0.7.1 (2026-12-01): gece testi
Skill davranışı değişmedi; yalnızca test sonuçları eklendi (`tests/gece-testi/`).
- **Yöntem:** Sorular ve cevap anahtarı testten önce yazıldı, başka bir ajanca resmî metinden doğrulandı ve SHA-256 ile mühürlendi (mühür sonradan doğrulandı). Kurul oturumları ayrı ayrı ve anahtardan habersiz çalıştı. Her rapor iki bağımsız değerlendiriciyle puanlandı. Anahtar artık depoda (`tests/gece-testi/ANAHTAR.md`).
- **Yeni alanlar:** aile (Hızlı, vatandaş) 5,5/6 · 5/6; tüketici (Hızlı, vatandaş) 4,5/6 · 4,5/6; idare (Hızlı, hâkim) 4/5 · 4/5; ticaret (Dengeli, avukat) 5/5 · 5/5. Dördü de yanlış öncülü düzeltti.
- **Akademisyen (anayasa):** Tam 4,5/6 · 4,5/6, Hızlı 5,5/6 · 5,5/6, ama ikisi de **anahtara göre başarısız**. Hukuki öz doğruydu; raporlar okumadıkları yazarlara ve kararlara "okunmadı" etiketiyle isimle atıf yaptı. Skill bunu yasaklamıyor; anahtar başarısızlık sayıyor. Düzeltilmedi, karar bekliyor.
- **2. tur ilk kez sınandı:** Hızlı ve Dengeli'de bozuk Kaynak Dosyası 1. turda kurulu yanılttı, yorumcular itiraz etti (UYUMSUZ), 2. turda karar düzeldi. Tam kurulda hata karardan önce yakalandı ve 2. tur açılmadı (sınanamadı).
- **Güvenlik kapısı:** üç kademede de ilk mesajda doğru çalıştı. İkinci mesaj sınanmadı.
- **Bulunan sorunlar (düzeltilmedi):** iki vatandaş raporu kelime sınırını aştı (Hızlı 647/600, Dengeli 894/750); bozuk ✅ alıntıyı Kaynak Dosyası'nı gören yorumcular çoğunlukla kaçırdı, kör denetçiler yakaladı.
- Sınırlar: her soru tek çalıştırma; anahtarı bir avukat doğrulamadı. DeepSeek, Codex, Grok Build ve avukat incelemesi bu testte yapılmadı.

## 0.7.0 (2026-11-30)
- **Üç kademe:** tam kurul (`hukuk-kurulu`, değişmedi) yanına iki ayrı skill eklendi. **Dengeli** (`hukuk-kurulu-dengeli`): 2 masa × 3 araştırmacı, 6 üye, 12 yorumcu (4'ü kör), en fazla 5 tur, ilk tur ≈33 çağrı. **Hızlı** (`hukuk-kurulu-hizli`): 1 masa × 3 araştırmacı, 4 üye, tartışma turu yok, 6 yorumcu (3'ü kör), en fazla 3 tur, ilk tur ≈16 çağrı. Hafif kademeler sınırlı test edildi (aşağıda).
- Korunan parçalar testlere göre seçildi: kör denetçiler (zor hata testinde 15/15) ve uzmanların zorunlu doğrulama araması (%11 → %83). Küçülen şey bakış açısı ve denetçi sayısıdır.
- **Ortak kurallar tek kaynaktan:** temel kurallar ve İnternet Kuralları tam kurulda `ORTAK` işaretleri arasında durur; `scripts/kademeleri-esitle.py` bunları ve `references/` dosyalarını diğer iki kademeye kopyalar (`--kontrol` ile fark denetimi).
- Tam kurulun açıklaması "hızlı" / "dengeli" isteklerini ilgili skill'e yönlendirir; onay mesajı hafif kademeleri anar.
- **Kademe testi** (`tests/kademe-testi/`, `tests/zor-hata/sonuclar-0.7.0/`): zor hata testi Dengeli 36/36, Hızlı 18/18, Yorumcular Başkanları 6/6 doğru. Bağımsız testin soruları: Hızlı 5,5/6 · 4,5/5 · 5/5, Dengeli (C) 5/5. "UYUMLU, DÜZELTME ŞARTIYLA" yolu ilk kez tetiklendi (2 çalıştırma) ve çalıştı. Örneklem küçük; yöntem sınırları sonuç dosyasında.
- Token rakamları ölçümle düzeltildi: ajan başına kullanım tahmin edilen 50-75 bin değil, çoğunlukla 70-110 bin. Dengeli ilk tur 32 değil 33 çağrı (hesap hatası düzeltildi).
- **Rapor uzunluğu sınırları:** kademe ve kullanıcı tipine göre rapor dosyasının tamamı için kesin kelime sınırı (Hızlı 600/1.000/1.200/1.500; Dengeli 750/1.200/1.500/2.000). **Tam kurulda kelime sınırı yoktur**; Özet, tekrar etmeme ve okunurluk kuralları orada da geçerlidir. Kurul süreci ayrı **Süreç Dosyası**'na (`...-surec.md`) taşındı; raporda 120 kelimelik Ek kalır. Hafif kademelerde rapordan sonra `wc -w` ile **uzunluk denetimi**; kısaltma sırası ve asla kısaltılmayacaklar listesi (öncülü düzelten cümle ve dayanağı dahil). Numaralandırma, kısaltma ve sembol kullanımı için okunurluk kuralları. Kurallar ortak `rapor-sablonu.md`'de, üç kademeye eşitlenir. Test: dört rapor 2.086-3.049 kelimeden sınırın altına (998-1.200) indi; puanlar korundu (bkz. `tests/kademe-testi/SONUCLAR.md`, bölüm 3).
- Bulgu: bağımsız testin C anahtarı HMK 107/2'ye atıf yapıyor; 7589 sayılı Kanunla HMK 107 kaldırıldı ve kısmi davada artırım HMK 109/4'e geçti. Anahtarın güncellenmesi gerekiyor.

## 0.6.1 (2026-11-30)
Üç gerçek kullanım geri bildirimine göre (iki Codex, bir Claude Code; 0.5.0). **Bu sürüm henüz ayrıca test edilmedi.**
- **Can güvenliği kapısı sıkılaştı:** "süren ya da yakın tehlike" ile "geçmişte kalmış olay" ayrıldı. Yakın tehlikede hiçbir alt ajan başlamaz; önce 112 / ALO 183 / KADES / 6284 bilgisi verilir ve "Şu an güvende misiniz?" diye sorulur. Kurul ancak açık bir "evet"le toplanır. Kontrol kullanıcının her cevabından sonra tekrarlanır. (Codex'te kullanıcı yakın tehlike bildirdiği hâlde kurul toplanmıştı.)
- **Süre/maliyet bilgisi ve açık onay:** onay alınmadan alt ajan başlamaz. Rakamlar SKILL.md ve README'de aynı: 20-60 dk; ilk tur 48 çağrı ve 3-4 M token, sonraki turlar 32 çağrı ve 2-2,5 M token.
- **Ortak İnternet Kuralları:** sertifika denetimi kapatılmaz (`curl -k` denemeleri görülmüştü); araç özeti ve çıkarılamayan PDF tam metin sayılmaz; kaynaktaki üçüncü kişi adları aktarılmaz; indirmeler tek bir geçici klasöre yapılır.
- **Metinler özetlenmez:** kurul üyelerine, iki Başkan'a ve Yorumcular Başkanı'na görüşler tam metin aktarılır; partiler hâlinde çalışmak serbest, özetlemek değil.
- **Karşı Tez Raportörü (2.5. adım):** Başkan'dan önce, kurulun çizgisine karşı kaynaklı en güçlü tezi kuran bir ajan; Başkan ona cevap verir. (10 üye ortak Kaynak Dosyası yüzünden aynı çizgide birleşmişti.)
- **"UYUMLU, DÜZELTME ŞARTIYLA" sonucu:** kararın yönünü değiştirmeyen zorunlu bir düzeltmeyi yalnızca Kurul Başkanı yapar, bir denetçi değişen adımı kontrol eder; tam tur açılmaz. Ana ajan düzeltmeyi kendisi yapmaz.
- **Rapordan önce kontrol listesi** ve rapor Ek'inde **"Süreçten sapmalar"** bölümü.
- **Soru turlarında olgu kontrolü:** belge türü ve tarihi (ret yazısı mı, ödeme emri mi), tutarın ait olduğu dönem ve ödeme durumu, kullanıcının çelişen ifadeleri.
- Belge düzeltmeleri: "dört etiket" ifadesi, Kısa Cevap'ın satır sayısı (5 + isteğe bağlı 6.), README'de Codex durumu, kurulum sürümünü not etme, PDF notu.
- Test setine **S5** (güvenlik kapısı davranış testi) ve **S6** (sosyal güvenlik, kanun değişikliği) eklendi.
- **S6'nın ANA noktası bir hukukçu tarafından doğrulandı:** Codex'teki kullanıcı çalıştırmasının Bağ-Kur sonucu (yalnızca destek süresiyle çakışan aylar için iptal ve iade, kesin değil). README'nin test, ortam ve model bölümleri buna göre güncellendi. DESTEK noktaları henüz doğrulanmadı.

## 0.6.0 (2026-11-30)
- **Doğrulama kuralı keskinleşti:** uzmanlar ve denetçiler dayanağın yalnızca yayımlandığını değil, içeriğini (madde metni, hüküm fıkrası, "iptaline" mi "reddine" mi) okur; künye alıntı sayılmaz. (D testinde Z3'ü kaçıran 4 uzmanın hepsi yalnızca yayım bilgisine bakmıştı.)
- **Daha kısa raporlar:** her profil en fazla 250 kelimelik bir Özet'le başlar; kelime bütçeleri (vatandaş 800, avukat 1.500, hâkim 1.800, akademisyen 2.500); kurul süreci Ek'e taşındı. (Bağımsız değerlendiriciler 3.000–4.300 kelimelik raporları fazla uzun buldu.)
- **Türk hukuku MCP araçları:** `turk-hukuku-mevzuat` ve `turk-hukuku-ictihat` (açık kaynak, yerel) varsa ajanlar kanun maddelerini ve kararları resmî tam metinden okur. README'ye sabit sürümle kurulum eklendi.

- **Bağımsız test 2** (`tests/bagimsiz-test-2/`): MCP araçlarıyla, 2026 değişikliği HMK 109/4 üzerine; E 4,5/5, F 5/5 · 4,5/5; kurulsuz karşılaştırmada tam kurul biraz daha iyi; ✅ oranı %56–73.
- GitHub: `hatali-tavsiye` ve `oneri` etiketleri, Discussions ve Issue sayfasında Discussions bağlantısı.

## 0.5.0 (2026-11-30)
- **Platformdan bağımsız talimatlar:** skill artık Claude Code'a özgü araç adlarına bağlı değil; Codex (OpenAI), Grok Build ve DeepSeek API'siyle Claude Code için kurulum talimatları eklendi. Bu ortamlar **henüz test edilmedi.**
- **Çalışma ortamı şartı:** bağımsız alt ajan, web araması ve sayfa okuma yoksa (ör. sohbet uygulamaları) skill kurulu toplamaz ve rolleri tek sohbette canlandırmaz; kullanıcıya nedenini söyler.
- **Bağımsız test** (`tests/bagimsiz-test/`): önceden mühürlü anahtar, ayrı oturumlarda habersiz çalışan kurul, iki bağımsız değerlendirici. 3/3 yanlış öncül düzeltildi.
- **Zor hata testi 0.5.0 ile tekrarlandı** (`tests/zor-hata/sonuclar-0.5.0/`): yakalama 19/57 → 51/57; bağımsız sayımcılarla doğrulandı.
- **Eşzamanlılık sınırı düşük ortamlar:** ajanlar partiler hâlinde çalışır; bir partinin cevapları sonrakine verilmez.

## 0.4.0 (2026-11-30)
Zor hata testinin sonuçlarına göre (bkz. `tests/sonuclar.md`, bölüm 3). **Bu sürüm henüz ayrıca test edilmedi.**
- **Kör denetçi sayısı 3'ten 5'e çıktı:** 2 uzman yorumcu (doçent ve arabulucu) kör denetçiye çevrildi. Toplam yine 19: 10 uzman + 9 denetçi (5'i kör). Gerekçe: kör denetçiler 9/9, uzmanlar 4/36.
- **Yeni numaralandırma:** uzmanlar 1–10, denetçiler 11–19; kör denetçiler 11, 13, 15, 17, 19. Yeni kör roller: 11 sonuç dayanağı denetçisi, 19 alıntı denetçisi.
- **Uzmanlara zorunlu doğrulama araması:** Her uzman önce kararın sonucunu belirleyen dayanağı Kaynak Dosyası'ndan değil kaynağın kendisinden açar; cevaba DOĞRULAMA satırı eklendi (1 zorunlu + en fazla 1 ek arama).
- **Yorumcular Başkanı'na uyarı:** kör denetçilerin kaynaklı itirazlarına ve DOĞRULAMA satırlarına özellikle bakar; çoğunluğun yan bir soruna yığılabileceğini gözetir (zor hata testindeki sürü etkisi).
- Maliyet tahmini: ilk tur ~2,7–3,3M, sonraki turlar ~2,2M token (yaklaşık %5–10 artış).

## 0.3.0 (2026-11-30)
- **İki bağımsız Araştırma Masası** (2 × 3 araştırmacı). Masalar arası farklar ⚔️ olarak işaretlenir.
- **Kör Kaynak Denetçileri** (13, 15, 17): Kaynak Dosyası'nı görmeden kararı sıfırdan sınar.
- **Alıntı doğrulaması:** ✅ her dayanakta kaynaktan birebir kısa alıntı; son kontrolde alıntılar sayfada doğrulanır.
- **Tam metin erişimi:** Türk mevzuatı/içtihadı için MCP aracı varsa önce o kullanılır.
- **Yargı mensupları için:** "Nihai Değerlendirme" dili, Yorum Seçenekleri tablosu, kritik adımlarda resmî dayanak ölçütü.
- **Kullanıcı tipine göre rapor profilleri** (vatandaş kısa, akademisyen ayrıntılı).
- **Gizlilik Kontrolü** adımı.
- Model kuralı: bütün ajanlar ana oturumun modelini kullanır; maliyet için doğruluktan ödün verilmez.
- `tests/` test seti (4 soru + ekim deneyi), eşik analizi betiği, kalibrasyon ölçümü, GitHub Issue/PR şablonları.
- Testten sonra: yargı mensubu ölçütü (c), yalnız alıntı eksikliğinde tur açmaz; son kontrolde düzeltilir.
- Zor hata testi eklendi (`tests/zor-hata/`): Kaynak Dosyası'na konan 3 uydurma "resmî" bilginin 3'ü de yakalandı; kör denetçiler 9/9.

## 0.2.0 (2026-11-29)
- `⚠️ Çıkarım` etiketi ve Kaynak Dosyası'nda bulgu/çıkarım ayrımı.
- Kritik olguların kurul öncesinde kullanıcıya sorulması (0.6. adım).
- Süre ve tarih kuralı (sürenin başladığı olay ve kontrol belgesi).
- 🔎 "Avukata doğrulatın" uyarısı ve Terimler Sözlüğü.

## 0.1.0 (2026-11-29)
- İlk sürüm: Araştırma Masası, 10 kişilik kurul + Başkan, 19 bağımsız yorumcu + Yorumcular Başkanı, en fazla 10 tur, Doğrulama Turu.
