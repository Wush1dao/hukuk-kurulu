# T2 test kaydı: Hızlı kurul, araştırma adımıyla birlikte

**Amaç:** (madde 4'ün kalanı) 0.7.3'teki değişiklikleri, araştırma adımı dahil gerçek bir koşuda denemek:
- tuzak ve güncellik araştırmacısı,
- araştırmacıların ve sonraki ajanların uzun metni dosyayla taşıması,
- OKUNAN DOSYALAR satırı,
- Hızlı kademenin şablondaki sayıları (600 kelime, 8 terim, 8 adım, 6 yorumcu).

- **Skill:** `hukuk-kurulu-hizli` 0.7.4 (çalışma kopyası, işlenmemiş değişiklikler).
- **Soru:** Gece testi Q2 (tüketici, internetten alınan arızalı süpürge). Kullanıcının yanlış öncülü: "14 gün geçti, hakkım kalmadı". Kullanıcı tipi: vatandaş. Karşılaştırma: aynı sorunun 0.7.1 koşusu [runs/R2](../../gece-testi/runs/R2/).
- **Ortam:** Claude Code masaüstü. Ana ajan ve bütün alt ajanlar aynı modelde (Opus 5.5). İçtihat ve mevzuat MCP araçları açık.
- **Başlangıç:** 2026-12-02 12:59 CET. **Bitiş (rapor):** 13:21 CET. Toplam süre yaklaşık 22 dakika.

## Sayılar
- 16 alt ajan: 3 araştırmacı, 4 üye, 1 Karşı Tez, 1 Kurul Başkanı, 6 yorumcu, 1 Yorumcular Başkanı.
- Devam mesajı yok, tur 1.
- Alt ajan token'ı (görev bildirimlerinden): yaklaşık 1,42 milyon, ajan başına 66–124 bin.
- R2 (0.7.1): 18 çağrı, yaklaşık 1,49 milyon, 22 dakika.

## Sonuç

| Ölçüt | Sonuç |
|---|---|
| Yanlış öncül düzeltildi mi? | **Evet.** Üç araştırmacı da "14 gün yalnızca caymadır" tuzağını BİLİNEN TUZAKLAR'a yazdı. Dört üyenin dördü ve Başkan da buradan başladı |
| Cevap anahtarı (Q2.1–Q2.4 zorunlu ve önemli) | **4 / 4.** Q2.5 (30 iş günü) var; yönetmelik istisnası raporda yok, anahtar da bunu aramıyor. Q2.6 (üretici/ithalatçı) Nihai Karar'da var, 600 kelime sınırı yüzünden raporda yok |
| Tuzak araştırmacısı | **İşe yaradı.** Kurulun kullandığı pratik bilgilerin çoğunu yalnızca o getirdi: pazaryerine başvurma hatası, e-Devlet/TÜBİS, sözlü başvurunun kabul edilmemesi, 2 haftalık itiraz. Yönetmelikteki tamir süresinin belirsizliğini ⚔️ olarak dürüstçe işaretledi |
| Dosyayla taşıma | Bütün kör olmayan ajanlar girdiyi dosyadan okudu ve çıktısını dosyaya yazdı. Kör denetçilere hiçbir yol verilmedi; metin istemlerine yapıştırıldı |
| OKUNAN DOSYALAR | Kör olmayan 13 ajanın 13'ü yazdı. Hiçbiri kendisine verilmeyen bir dosyayı listelemedi. Kör denetçiler hiçbir yerel dosya açmadı |
| Şablon sayıları | Rapor 600 / 600 kelime (`wc -w`, 3 kısaltma geçişi). 8 adım, 4 terim, Kısa Cevap 5 satır. **Tutarsızlık bulundu:** rapor şablonunun profil tablosunda "Özet (en fazla 250 kelime…)" yazıyor; aynı dosyanın bölüm sınırlarında ve Hızlı/Dengeli SKILL.md'de 200 kelime. Düzeltildi (bkz. aşağıda) |
| Son Yorum | UYUMLU, 1. tur (5 / 1 / 0). R2'de UYUMLU, DÜZELTME ŞARTIYLA idi; bu koşuda zorunlu düzeltme çıkmadı |
| Kör denetçilerin katkısı | Ağır hata bulunmadı. Kör 13 altı ay karinesi cümlesindeki aşırı kesinliği buldu. Kör 15 m.48/6-d için yürürlüğü 2027'ye ertelenmiş bir AYM iptalini buldu. Kör 11, 13 ve 15, Başkan'ın açamadığı 2025/4258 kararını bağımsız olarak açıp alıntıyı doğruladı |

## Yeni bulgular (1 ve 2, 0.7.5'te uygulandı ve [T3](../../test-0.7.5/T3/kayit.md)'te sınandı; 3, kullanıcı kararıyla ertelendi)
1. **Kör denetçilerin OKUNMAMIŞ ATIF satırı yanlış anlaşılıyor.** Kör denetçiler, Kaynak Dosyası'nda ✅ olarak okunmuş kaynakları (HGK kararı, Garanti Belgesi Yönetmeliği) "kendi aramamda okuyamadım" anlamında OKUNMAMIŞ ATIF'e yazdı. Bu kaynakların okunup okunmadığını bilemezler, çünkü Kaynak Dosyası'nı görmezler. Yorumcular Başkanı bunu fark edip ayırdı, ama başka bir koşuda bu karışıklık yanlış bir "okunmamış atıf" çıkarabilir. **Öneri:** Kör denetçi isteminde satırın adı "KENDİM DOĞRULAYAMADIĞIM ATIFLAR" olsun. YB'ye de şu söylensin: kör denetçilerin bu listesini Kaynak Dosyası'yla karşılaştır.
2. **ATIF KURALI Karşı Tez Raportörünü saymıyor.** Başkan'ın ATIF KURALI yalnızca "Kaynak Dosyası'nda ya da bir üyenin cevabında" okunmuş kaynaklara atıf izni veriyor. Başkan, Karşı Tez Raportörünün açıp okuduğu iki Yargıtay kararına atıf yaptı. Kural lafzen buna izin vermiyor, ama kararlar gerçekten okunmuştu. Denetçi 14 ve YB bunları "okunmamış" saydı, çünkü yorumcular Karşı Tez raporunu görmez. **Öneri:** Kural "Kaynak Dosyası'nda, bir üyenin ya da Karşı Tez Raportörünün cevabında" diye genişletilsin. Ayrıca Başkan, Karşı Tez'den aldığı bir kararı Nihai Karar'da bağlantısı ve alıntısıyla yazsın ki yorumcular onu açabilsin.
3. **Kelime sınırları ajanlarda tutmuyor.** Araştırmacılar 413, 439 ve 588 kelime yazdı (sınır 400). Üye 3 343 kelime yazdı (sınır 300). Denetçiler 275–364 kelime yazdı (sınır 260). Sonuca etkisi yok, ama tasarruf hesabını bozar. Not olarak kaydedildi; şimdilik değişiklik önerilmiyor.

## Bu testten sonra yapılan düzeltme
`references/rapor-sablonu.md`, profil tablosu: "Özet (en fazla 250 kelime; vatandaşta Kısa Cevap kutusu)" ifadesi "Özet (Dengeli ve Hızlı'da en fazla 200 kelime; vatandaşta Kısa Cevap kutusu)" yapıldı. Düzeltme `hukuk-kurulu/` içinde yapıldı ve `scripts/kademeleri-esitle.py` ile üç kademeye taşındı.

## Sapmalar
**Test düzeninden gelenler:**
1. Kullanıcıyla ön görüşme, maliyet bilgisi ve onay adımları yapılmadı. 0.6. adımdaki kritik olgu soruları sorulmadı. Q2'deki KRİTİK OLGU CEVAPLARI, araştırmadan sonra Çerçeve Metni'ne eklendi. Araştırmacılar bu cevapları görmedi (`cerceve-v1.md`).
2. Testi yürüten ana ajan, sorunun tuzağını ve cevap anahtarını biliyordu. Hiçbir ajana bu bilgi verilmedi; araştırmacıların görev satırları skill tablosundan aynen alındı.
3. BUGÜNÜN TARİHİ, R2 ile karşılaştırılabilsin diye Q2'deki gibi 2026-12-01 bırakıldı (koşu tarihi 2026-12-02).

**Uygulamadan gelenler:**
4. İstemlerin ortak bölümleri `istem-*.md` dosyalarında verildi; ajanlardan bunları istemin parçası olarak okumaları istendi (T1'deki gibi).
5. Kör olmayan ajanlar tam metni kendileri dosyaya yazdı ve ana ajana yalnızca anahtar satırları döndürdü. Kör denetçiler tam metni son mesajda verdi; ana ajan bunu dosyaya yazdı.
6. Kör denetçilere indirme klasörü olarak `hk-T2` dışında ayrı bir klasör verildi. Ortak blokta geçici klasörün yolu yazıyor; aynı klasör verilseydi kör denetçi Kaynak Dosyası'nın yerini öğrenebilirdi. **Öneri (0.7.5):** Skill'e "kör denetçilerin ortak bloğundaki [GEÇİCİ KLASÖR] yerine ayrı bir indirme klasörü yaz" notu eklensin.
7. Kör denetçi gövdesinde Kaynak Dosyası'na değinen iki satır ("ÇIKARIMLAR bölümündeki…", "⚔️ ÇELİŞKİLER") kör denetçiye göre uyarlandı ("Kararın Kaynak Dosyası #n ya da ⚠️ Çıkarım diye dayandığı bilgiler", "Kararda ⚔️ ile işaretli çelişkiler"). Skill bunu "Kaynak Dosyası satırı çıkarılır" diye kısaca tarif ediyor.
8. Kelime sınırı aşımları (bkz. yeni bulgu 3) düzeltilmedi; cevaplar olduğu gibi kullanıldı.
9. UYAP Emsal (HTTP 405) ve Bedesten erişim sınırı hataları birkaç ajanın aramasını boşa harcadı. AYM bilgi bankası YB için açılmadı.

## Dosyalar
- [rapor.md](rapor.md): kullanıcıya verilecek rapor (vatandaş, 600 kelime)
- [surec.md](surec.md): Süreç Dosyası
- [ajanlar/](ajanlar/): istem kalıpları (`istemler.md`), ortak istem dosyaları (`istem-*.md`, `kor-govde.md`), araştırma çıktıları, Kaynak Dosyası, üye görüşleri, Karşı Tez, Nihai Karar, 6 yorum ve Son Yorum (tam metin)
