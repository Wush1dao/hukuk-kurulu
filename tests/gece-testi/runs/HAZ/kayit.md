# HAZ (hazırlık) oturumu kaydı

- Başlangıç: 2026-12-01 01.50 CET · Mühür: 01.55 CET (son tarih 02.25'ti; zamanında bitti).
- Git commit / push yapılmadı.

## Ne yapıldı
1. `PLAN.md` ve biçim için `tests/bagimsiz-test/CEVAP-ANAHTARI.md` okundu.
2. **5 yazar alt ajan** (general-purpose, her soru için bir tane) başlatıldı. Her biri konusunu seçti, resmî metni `turk-hukuku-mevzuat` MCP'si (`madde_getir`, mevzuat.gov.tr konsolide metin) ile okudu, `sorular/Qn.md` ve `hukuk-kurulu-anahtar/parca/Qn-taslak.md` dosyalarını yazdı. Ortak talimat: uydurma madde, tarih ya da karar no yasak; okunmayan bilgi madde yapılamaz; daha önceki testlerin konuları (TCK 131, işe iade, kısmi ıslah, mirasın reddi) kullanılamaz.
3. **5 doğrulayıcı alt ajan** başlatıldı. Her biri taslağı yazmamış yeni bir ajandı. Her maddeyi resmî metinden yeniden okudu, sonra `Qn-dogrulanmis.md` ve `Qn-dogrulama-notu.md` dosyalarını yazdı. Beş bölümün beşi de GEÇTİ.
4. Doğrulanmış bölümler `ANAHTAR.md`'de birleştirildi (17 ZORUNLU madde). Soru dosyalarının sızıntı ve biçim kontrolü yeniden yapıldı: 7 başlığın hepsi her dosyada var.
5. Mühür: `MUHUR.md`.

Toplam alt ajan: **10** (5 yazar + 5 doğrulayıcı).

Yanlış öncüllü sorular: Q1, Q2, Q3, Q4 ve Q5'in hepsi. Q5'te yanlış öncüle ek olarak bir yorum tartışması da var: gerekçenin bağlayıcılığı.

## Doğrulamada düzeltilen ya da çıkarılan maddeler
Çıkarılan madde yok. Düzeltmeler:
- **Q1** (4 düzeltme):
  - Q1.1: atıf "220/2" yerine "m.220 bent 2".
  - Q1.3: atıf "219/2-4" yerine "m.219/2 bent 4"; ayrıca m.221/2 eklendi.
  - Q1.4: m.235/1 alıntısı eklendi.
  - Q1.5: kaynak "222/1 ve 222/3" yerine yalnız "222/3".
- **Q2** (1 düzeltme): Q2.5 genişletildi. 11/4'teki m.58 yönetmelik istisnası eklendi ve sürenin başlangıcı "talebin yöneltilmesinden itibaren" olarak düzeltildi. Yönetmelikteki tamir süresi okunmadığı için gün sayısı yazılmadı. Q2.4'te "yaklaşık 43 gün" ifadesi kesinleştirildi.
- **Q3** (2 düzeltme):
  - Q3.2: süre hesabı kesinleştirildi (21/22 Nisan 2026; 23 Nisan son güne denk gelmiyor) ve m.8/2 alıntısı eklendi.
  - Q3.3: "re'sen" kelimesinin kanunda geçmediği notu eklendi; sonuç m.14/3-e ve m.14/6'dan çıkıyor.
- **Q4** (1 düzeltme, 2 ekleme):
  - Q4.2: kesin bitiş günü ("12 Mart") ZORUNLU'dan çıkarıldı. m.796/3 ile m.817/1'in birlikte okunmasına göre süre 12 ya da 13 Mart'ta doluyor; sonuç değişmiyor. m.816/2 ve m.817/1 kaynaklara eklendi.
  - Q4.3: ifade netleştirildi.
  - Q4.5: m.732/1 alıntısı eklendi.
- **Q5** (1 düzeltme): Q5.5 yeniden çerçevelendi: lafızda açık bir yasak yok, ama bu "TBMM serbest" anlamına gelmez. Doğrulayıcı AYM E.1995/56, K.1995/60 (K.T. 01.12.1995, RG 07.12.1995-22486) kararının tam metnini `turk-hukuku-ictihat` ile açıp okudu ve maddeye ekledi. Madde ÖNEMLİ düzeyinde kaldı.

## Soru dosyalarında yapılan sızıntı düzeltmeleri
- **Q3**: "cevap, başvurudan itibaren 30 gün dolmadan verilmiştir" ifadesi 30 günlük zımni ret süresini ele veriyordu. "başvurudan 18 gün sonra tebliğ edilmiştir" olarak değiştirildi.
- **Q5**: "(iptal hükmü 10 Aralık 2026'da yürürlüğe girer)" parantezi yanlış öncülün cevabını veriyordu ve kaldırıldı. "yayımdan başlayarak dokuz ay" olgusu duruyor.

## Notlar
- Anahtar ağırlıkla mevzuat maddelerine dayanıyor. Tek içtihat atfı Q5.5'teki AYM kararı; doğrulayıcı onu tam metninden okudu. Rapordan numaralı atıf zorunlu tutulmadı.
- Q2: tüketici hakem heyetinin 2026 parasal sınırı okunmadığı için anahtara madde yapılmadı.
- Taslak ve doğrulama notları `<ANAHTAR_KLASORU>/parca/` altında duruyor. Bu klasör depo dışında; kurul oturumları onu okumaz.
