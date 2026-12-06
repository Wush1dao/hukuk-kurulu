# ⚖️ Hukuk Kurulu: Türk hukuku için yapay zekâ danışma kurulu skill'i

Hukuk sorunuzu tek bir yapay zekâ cevabına bırakmayın. **Hukuk Kurulu** önce internetten gerçek kaynakları toplar. Sonra sorunuzu birbirine zıt düşünen 5 uzmana bu kaynaklarla tartıştırır ve Kurul Başkanı'na karar verdirir. Ardından bu kararı 11 bağımsız yorumcuya denetletir. Bunların 7'si kaynak denetçisidir; 5'i ortak kaynak dosyasını hiç görmeden kararı sıfırdan sınar. İki taraf uzlaşana kadar süreç tekrar eder. Size, kaynakla sınanmış tavsiye ve kararın tüm hikâyesi ulaşır.

> ⚠️ **Bu araç hukuki mütalaa veya avukatlık hizmeti değildir.** Yalnızca tavsiye verir. Yapay zekâ hata yapabilir. Raporda 🟡, ⚠️ ya da ⚔️ ile işaretlenen her dayanağı resmî kaynaklardan kontrol edin.

## Üç kademe

Aynı kaynak kuralları, üç farklı büyüklük. Hepsi ayrı bir skill'dir; birini, ikisini ya da üçünü birden kurabilirsiniz.

| | ⚖️ **Tam Kurul** | ⚖️ **Dengeli Kurul** | ⚡ **Hızlı Kurul** |
|---|---|---|---|
| Kimin için | Hâkim, savcı, avukat; yüksek riskli dosyalar | Avukat, akademisyen; orta riskli sorular | Vatandaşlar, günlük sorunlar, hızlı cevap |
| Nasıl çağrılır | "**Hukuk kurulunu topla**" | "**Dengeli hukuk kurulu**" | "**Hızlı hukuk kurulu**" |
| Skill klasörü | `hukuk-kurulu` | `hukuk-kurulu-dengeli` | `hukuk-kurulu-hizli` |
| Araştırma Masası | 2 masa × 2 | 2 masa × 2 | 1 masa × 3 |
| Kurul | 5 üye + Başkan | 4 üye + Başkan | 4 üye + Başkan (tartışma turu yok) |
| Bağımsız yorumcu | 11 (5'i kör) | 8 (4'ü kör) | 6 (3'ü kör) |
| Tur sınırı | 5 | 3 | 2 |
| Model | Rol bazlı: başkanlar ve denetçiler en güçlü modelde, araştırmacı, üye ve uzman yorumcular Sonnet'te | Rol bazlı (Tam ile aynı) | Rol bazlı (Tam ile aynı) |
| Rapor | Kelime sınırı yok | Kelime sınırlı | Kelime sınırlı |
| İlk tur | ≈28 ajan · 17-27 $ (0.11.0 ölçümü) | ≈23 ajan · ≈15-17 $ (tahmin) | ≈16 ajan · ≈12-14 $ (tahmin) |
| Süre | 20-40 dk | ≈15-40 dk (tahmin) | ≈8-20 dk (tahmin) |
| Test durumu | ✅ Test edildi (aşağıda). 0.11.0 kadrosu ve rol bazlı model: üç soruda zorunlu maddelerin hepsi geçti ([sonuç](tests/test-0.11.0/SONUC.md)). Gece testinde: akademisyen sorusu anahtara göre başarısız (okunmamış kaynağa atıf); 0.7.2 yeniden testinde 5/6 · 5/6 ile geçti; 2. tur çalıştı (0.7.4 testi) | 🔸 Sınırlı test (önceki 6 üye / 12 yorumculu kadroyla): zor hata 36/36, doğal test 5/5 (2 soru); 2. tur çalıştı. 0.11.0'ın küçük kadrosu henüz test edilmedi | 🔸 Sınırlı test (tek modelle): zor hata 18/18, doğal test 8 soru (7'si geçti, akademisyen sorusu başarısız; 0.7.2 yeniden testinde 4/6 · 4/6 ile geçti); 2. tur çalıştı . 0.11.0'ın rol bazlı modeli henüz test edilmedi |

**Hafif kademeler neyi korur?** Üçünde de uydurma kaynak yasağı, ✅ için birebir alıntı, kör denetçiler, uzmanların zorunlu doğrulama araması, Karşı Tez Raportörü, can güvenliği kapısı ve son kontroldeki alıntı doğrulaması aynıdır; temel kurallar üç skill'de birebir aynı metindir. Küçülen şey **genişliktir:** daha az bakış açısı, daha az bağımsız denetçi, Hızlı'da tek Araştırma Masası. Bu yüzden nadir bir hatayı yakalama ihtimali kademe küçüldükçe düşer. Hafif kademelerin raporu bunu başlığında söyler ("Hızlı Kurul", "Dengeli Kurul").

**Hafif kademelerin testi (0.7.0, [ayrıntı](tests/kademe-testi/SONUCLAR.md)):** Kaynak Dosyası'na konan üç uydurma "resmî" bilgiyi Dengeli panelin 12 yorumcusu 36/36, Hızlı panelin 6 yorumcusu 18/18 yakaladı; altı Yorumcular Başkanı'nın altısı doğru itirazla UYUMSUZ dedi. Bağımsız testin üç sorusunda (yanlış öncülle gelen savcı, hâkim, avukat) Hızlı kurul 5,5/6 · 4,5/5 · 5/5, Dengeli kurul avukat sorusunda 5/5 aldı (iki bağımsız değerlendirici, önceden mühürlü anahtar; tam kurul 5,5/6 · 5/5 · 5/5). Hızlı'nın geride kaldığı tek nokta, hâkim sorusunda adli tatilin etkisini açık bırakmasıydı. **Sınırlar:** her kademe her soruda bir kez çalıştı, süreci kurul oturumu değil yürütücü ajan yürüttü (yürütücü A ve B'nin cevabını biliyordu; bu yüzden birleştirme, son kontrol ve rapor ayrı ajanlara verildi). Bu sonuç "hafif kademe tam kurul kadar güvenilir" demek için yeterli değildir.

**Gece testi (0.7.1, [ayrıntı](tests/gece-testi/SONUCLAR.md)):** Kurul oturumları ayrı ayrı ve anahtardan habersiz çalıştı; anahtar önceden mühürlüydü, her rapor iki bağımsız değerlendiriciyle puanlandı. **Hızlı** kurul vatandaşın aile ve tüketici sorularında (5,5/6 · 5/6 ve 4,5/6 · 4,5/6) ve hâkimin idari yargılama sorusunda (4/5 · 4/5) yanlış öncülü düzeltti. Akademisyen sorusunda hukuki öz doğruydu (5,5/6), ama rapor okumadığı eserlere isimle atıf yaptığı için anahtara göre **başarısız** oldu; tam kurul da aynı soruda aynı nedenle başarısız oldu (4,5/6). 0.7.2'de skill okunmamış kaynağa isimle ya da numarayla atfı yasakladı. **Yeniden test (0.7.2, [ayrıntı](tests/gece-testi/yeniden-0.7.2/SONUC.md)):** aynı soruda Tam kurul 5/6 · 5/6, Hızlı 4/6 · 4/6 aldı; ikisinde de okunmamış kaynağa atıf yok, ikisi de geçti. Hızlı'nın puan kaybı rapor 1.500 kelimeye indirilirken bir dayanağın düşmesinden geldi. Okunmamış atıfları çoğunlukla son kontrol adımı çıkardı; kural tek kontrol noktasına dayanıyor. Her kademe tek kez çalıştı ve ana ajan testin amacını biliyordu. **Dengeli** kurul avukatın çek sorusunda 5/5 · 5/5 aldı. **2. tur** ilk kez sınandı: Kaynak Dosyası'na bilerek konan yanlış bilgi Hızlı'da ve Dengeli'de 1. turda kurulu yanılttı, yorumcular itiraz etti ve 2. turda karar düzeldi. Güvenlik kapısı üç kademede de ilk mesajda doğru çalıştı (alt ajan yok, 112 / ALO 183 / KADES / 6284 bilgisi, "Şu an güvende misiniz?"). **Sorunlar:** vatandaş raporlarından ikisi kelime sınırını aştı (647/600, 894/750); bozuk bilgiyi çoğunlukla kör denetçiler yakaladı. **Sınırlar:** her soru tek çalıştırma; anahtarı bir ajan yazdı ve başka bir ajan doğruladı, bir avukat doğrulamadı.

## Neden kaynak önce?

Testlerimizde, aynı modelden çıkan 30 bağımsız ajanın **hiçbiri** Yargıtay'ın kabul etmediği bir stratejiyi ağır hata olarak işaretlemedi. Ajanlar aynı yanlış bilgiyi paylaşıyordu. İnternette kaynak kontrol edebilen 4 ajandan ise **3'ü** hatayı doğru kararı göstererek yakaladı. Bu yüzden Hukuk Kurulu'nda tartışma modelin hafızasıyla değil, bir **Kaynak Dosyası** üzerinden yapılır.

## Nasıl çalışır?

```
Soru ──▶ Can güvenliği kontrolü ──▶ Süre/maliyet bilgisi ve onayınız ──▶ 2 bağımsız Araştırma Masası (2+2): Kaynak Dosyası
              │
              ▼
          5 Kurul Üyesi (2 zıt çift + 1) ──▶ Kurul içi tartışma ──▶ Karşı Tez Raportörü ──▶ Kurul Başkanı: Nihai Karar
                                                                                                │
                     ┌──────────────────────────────────────────────────────────────────────────┘
                     ▼
     11 Bağımsız Yorumcu (4 uzman + 7 kaynak denetçisi, 5'i kör) ──▶ Yorumcular Başkanı: Son Yorum
                     │
          UYUMLU ────┼──── UYUMSUZ ──▶ İtirazlar kurula döner, yeni tur (en fazla 5)
             │       └──── DÜZELTME ŞARTIYLA ──▶ Başkan yalnızca o adımı düzeltir, bir denetçi kontrol eder
             ▼
    Son kontrol (her tavsiye adımı kaynakla) ──▶ çelişki varsa Doğrulama Turu ──▶ Rapor
```

Resmî (✅) her dayanakta kaynaktan birebir kısa bir alıntı bulunur ve son kontrolde bu alıntı sayfada doğrulanır. Rapor, kullanıcı tipine göre farklı ayrıntıda yazılır: vatandaşa kısa ve sade, avukata strateji ve karşı taraf savunmaları, hâkime yorum seçenekleri tablosu, akademisyene öğreti tartışması.

Her dayanak bir güç etiketi alır: ✅ Resmî · 🟡 İkincil · ⚠️ Doğrulanamadı · ⚠️ Çıkarım (kaynakta açıkça yazmayan, kaynaktan varılan sonuç) · ⚔️ Çelişkili. Resmî kaynağı olmayan tavsiye adımları raporda **🔎 Avukata doğrulatın** işaretiyle gösterilir.

Araştırmadan sonra, kaynaklara göre cevabı değiştiren bir bilgi eksikse (ör. kiranın ödeme günü), kurul toplanmadan önce size **en fazla 3 kısa soru** sorulur. Bilmiyorsanız tavsiye koşullu yazılır: "Eğer ... ise ...".

## Ne kadar test edildi?

| Alan | Durum |
|---|---|
| Kira hukuku: iki haklı ihtar, tahliye (vatandaş) | ✅ 2 turda uzlaşı; yorumcular kaynak dosyasındaki bir çıkarım hatasını yakaladı |
| İş yargılaması: işe iade süresi (hâkim) | ✅ 1. turda doğru sonuç (18/1/0) |
| İş hukuku: evlilik nedeniyle istifa, kıdem (avukat) | ✅ 1. turda doğru sonuç (11/8/0) |
| Miras: borca batık tereke, 3 ay geçmiş (vatandaş) | ✅ 1. turda doğru sonuç (15/4/0) |
| Ceza: kamu görevlisine hakaret, şikâyet süresi (savcı) | ✅ 2. turda doğru sonuç (18/1/0) |
| Ekim deneyi: kararlara bilerek konan 6 ağır hata | ✅ 6/6 yakalandı; tek bir yorumcunun yakalama oranı %84–100 |
| Zor hata testi: Kaynak Dosyası'na konan 3 uydurma "resmî" bilgi | ✅ 3/3 yakalandı; kör denetçiler 9/9, uzmanlar 4/36; Yorumcular Başkanı 3/3 doğru itiraz |
| **Bağımsız test (0.5.0):** savcı, hâkim, avukat yanlış bir hukuki bilgiyle geliyor; kurul ayrı oturumlarda, anahtardan habersiz çalışıyor; anahtar önceden mühürlü, puanlama bağımsız | ✅ 3/3 öncül düzeltildi; puanlar 5,5/6 · 5/5 · 5/5 ([ayrıntı](tests/bagimsiz-test/SONUCLAR.md)) |
| **Bağımsız test 2 (0.6.0, MCP ile):** 2026'da yürürlüğe giren HMK 109/4 üzerine hâkim ve avukat soruları; aynı soru kurulsuz da çalıştırıldı | ✅ E 4,5/5, F 5/5 · 4,5/5; kör karşılaştırmada tam kurul kurulsuz sürümden biraz daha iyi (fark küçük); resmî kaynak oranı %40–55'ten %56–73'e çıktı ([ayrıntı](tests/bagimsiz-test-2/SONUCLAR.md)) |
| Sosyal güvenlik: genç girişimci Bağ-Kur desteğinin kanunla kaldırılması (vatandaş) · iki kullanıcı çalıştırması | ✅ **Codex çalıştırmasının sonucu bir hukukçu tarafından doğrulandı:** yalnızca destek süresiyle çakışan aylar için tahakkuk iptali ve yersiz tahsilat varsa iade ileri sürülebilir; sonuç kesin değil. 🔸 Claude Code çalıştırması 1. turda uzlaştı (11/8/0) ve denetçiler bir süre başlangıcı hatasını yakaladı, ama iade konusunda Codex'ten ayrıştı; bu çalıştırma hukukçuya ayrıca sorulmadı. Cevap anahtarının DESTEK noktaları 0.7.5'te resmî metinlerden doğrulandı (geçiş hükmü yok, 7566 m.23 ve m.38; iade 5510 m.89; ödeme emri ayrı yol) |
| Ceza: tehdit ve hakaret (vatandaş, Codex) · kullanıcı geri bildirimi | ⚠️ Hukuki çerçevede maddi hata bulunmadı; ama kullanıcı yakın tehlike bildirdiği hâlde kurul toplandı. Güvenlik kapısı 0.6.1'de düzeltildi; test senaryosu S5 eklendi |
| 2. tur (itirazın kurula dönüp düzeltilmesi) · gece testi 0.7.1, Kaynak Dosyası'na bilerek bozuk bilgi kondu | ✅ **Hızlı ve Dengeli'de çalıştı:** 1. turda kurul bozuk bilgiye dayandı, yorumcular itiraz etti (UYUMSUZ), 2. turda karar tersine döndü ve son rapor doğru çıktı. Dengeli'de hatayı yalnız 2 kör denetçi yakaladı. 🔸 **Tam kurulda sınanamadı:** hatayı Karşı Tez ve Kurul Başkanı karardan önce yakaladı, 2. tur açılmadı; rapor doğru ([ayrıntı](tests/gece-testi/SONUCLAR.md)) |
| Aile, idare, ticaret, tüketici hukuku; akademisyen kurulu · gece testi 0.7.1, önceden mühürlü anahtar, iki bağımsız değerlendirici | ✅ Aile (vatandaş, Hızlı) 5,5/6 · 5/6; tüketici (vatandaş, Hızlı) 4,5/6 · 4,5/6; idare (hâkim, Hızlı) 4/5 · 4/5; ticaret (avukat, Dengeli) 5/5 · 5/5: dördü de yanlış öncülü düzeltti. ❌ **Akademisyen (anayasa): Tam 4,5/6, Hızlı 5,5/6, ama ikisi de anahtara göre başarısız.** Hukuki öz doğru, fakat raporlar tam metnini okumadıkları yazarlara ve kararlara ("okunmadı" diye işaretleyerek) isimle atıf yaptı; anahtar bunu başarısızlık sayıyor ([ayrıntı](tests/gece-testi/SONUCLAR.md)). 0.7.2'de skill okunmamış kaynağa isimle ya da numarayla atfı yasakladı. ✅ **Yeniden test (0.7.2): Tam 5/6 · 5/6, Hızlı 4/6 · 4/6, ikisi de geçti;** okunmamış kaynağa atıf yok ([ayrıntı](tests/gece-testi/yeniden-0.7.2/SONUC.md)). |
| **0.7.4 testleri:** güvenlik kapısı sonraki mesajlarda (Hızlı, Tam); Tam kurulun 2. turu, bilerek bozulmuş Kaynak Dosyası; Hızlı kurul araştırma adımıyla (tüketici) | ✅ **Güvenlik kapısı:** iki çok mesajlı konuşmada süren ya da belirsiz tehlike varken onaya rağmen alt ajan başlatılmadı; kurul ancak kullanıcı güvende olduğunu söyleyince başladı ve süreç ortasında tehlike çıkınca durdu. ✅ **Tam kurul 2. tur:** Tur 1'de kurul bozuk alıntıya dayandı, Tur 2'de karar tersine döndü, doğru tavsiye rapora girdi. 🔸 Kaynak Dosyası'nı gören denetçiler bozuk alıntıyı **4'te 2** yakaladı (kör denetçiler 5/5); 0.7.5'te alıntı kontrolü "belirleyici" dayanağı zorunlu kıldı ve aynı kararla yeniden testte **8/8** yakaladılar ([kayıt](tests/test-0.7.5/alinti-kontrolu/kayit.md)). Kör denetçi satırı ve Karşı Tez atıflarına ilişkin 0.7.5 düzeltmeleri aynı tüketici sorusunda Hızlı kurulla sınandı: yanlış "okunmamış" bildirimleri tekrarlanmadı, UYUMLU 6/0/0 ([kayıt](tests/test-0.7.5/T3/kayit.md)); aynı koşuda bir üyenin okuduğu karara bağlantısız atıf görüldü, 0.7.6'da kural üyelerin okuduğu kaynakları da kapsayacak biçimde genişletildi ve sınandı (aşağıdaki satır). ✅ **Hızlı (tüketici):** 1. turda uzlaşı, anahtarın zorunlu ve önemli maddeleri 4/4, rapor 600/600 kelime ([ayrıntı](tests/test-0.7.4/SONUC.md)) |
| **0.7.6 ve 0.7.7 testleri:** üyelerin okuduğu kaynaklara atıf (Hızlı, tüketici, iki Başkan + 6 yorumcu + YB); kararın içinde aktarılan sözün alıntılanması (Üye 4, 6 tekrar) | ✅ **0.7.6:** iki Başkan da Kaynak Dosyası'nda olmayan kararları bağlantı, alıntı ve "(Üye n okudu)" kaydıyla yazdı; Denetçi 14 ve YB bunları okunmuş saydı, T3'teki yanlış "okunmamış" bildirimi tekrarlanmadı (UYUMLU, DÜZELTME ŞARTIYLA, 6/0/0; [kayıt](tests/test-0.7.6/uye-atfi/kayit.md)). Aynı koşuda bir üyenin, kararın içinde aktarılan eski bir bozmanın sözünü karara mal ettiği görüldü. ✅ **0.7.7:** bunu yasaklayan maddeyle karar alıntısı yapan 3 tekrarın 3'ünde alıntı doğru kişiye yüklendi, biri aktarılan metni açıkça ayırdı ([kayıt](tests/test-0.7.7/aktarilan-alinti/kayit.md)). Örneklem küçük |
| 0.4.0 değişiklikleri (5 kör denetçi, uzmanlara zorunlu doğrulama araması) | ✅ Zor hata testi yeni yapıyla tekrarlandı: yakalama 19/57'den **51/57**'ye çıktı; uzmanlar %11 → %83, kör denetçiler 15/15 ([ayrıntı](tests/sonuclar.md)) |

Ayrıntılar, sorular ve cevap anahtarı: [tests/](tests/). Cevap anahtarı henüz bir avukat tarafından doğrulanmadı.

> **Avukat incelemesi:** Bu skill henüz bir avukat tarafından incelenmedi. İnceleyen bir hukukçu olursa bu bölümde belirtilecek. Hukukçuysanız incelemenizi bir Issue olarak paylaşabilirsiniz.

## Kimler için?

Kurul, soran kişiye göre farklı uzmanlardan oluşur:

| Kullanıcı | Kurulda kimler var? |
|---|---|
| **Hâkim / Savcı** | Lafzi ve amaçsal yorumcular, Yargıtay içtihadı ve AYM/AİHM uzmanları, usul titizi ve maddi adalet savunucusu... |
| **Avukat** | Müvekkil savunucusu ve şeytanın avukatı, arabulucu ve dava avukatı, risk analisti, ekonomik analizci... |
| **Akademisyen / Öğrenci** | Pozitivist ve doğal hukukçu, karşılaştırmalı hukukçu, hukuk ekonomisi uzmanı, tarihsel yorumcu... |
| **Hukukçu olmayan vatandaş** | Hak savunucusu, karşı tarafın gözü, uzlaşmacı, süre uzmanı, delil uzmanı... Hepsi **sade dille** konuşur |

## Rapor neleri içerir?

Kurul iki dosya yazar:

**1. Rapor** (kısa, kararı vereceğiniz metin):
1. Özet (hukukçu olmayanlar için Kısa Cevap kutusu): sonuç, ilk adım, kaçırılmaması gereken süre, kime başvurulacağı, risk
2. Kurul Başkanı'nın duyurusu
3. Tavsiye adımları ve her birinin dayanağı (güç etiketli, ✅ için birebir alıntı), kaynakların çeliştiği noktalar, bilinen tuzaklar. Adımlar uygulanacak sırayla ve ne zaman yapılacağıyla yazılır ("Hemen:", "Karşı taraf reddederse:"); ana yol kapanırsa gidilecek yollar da gösterilir
4. **Süreler tablosu:** her süre, türü (hak düşürücü / zamanaşımı / usul süresi), başladığı olay, kontrol edilecek belge ve dayanağıyla
5. **Hukuki Harita:** soru başka alanlara da dokunuyorsa (ör. medeni hukuk sorusunda Anayasa, AİHS, icra, ceza) hangi hükmün bu olaya neden ve hangi yolla uygulandığı (doğrudan uygulama, yorumda ölçü, itiraz yoluyla iptal, bireysel başvuru), okunduysa emsaliyle
6. Riskler ve çekinceler; hukukçu olmayanlar için terimler sözlüğü
7. Kurul sürecinin en fazla 120 kelimelik özeti

**2. Süreç Dosyası** (ayrıntı isteyenler için): hangi üyenin neyi savunduğu, kararın geçtiği turlar, yorumcu tablosu, Yorumcular Başkanı'nın duyurusu, uyuşmazlıklar, kaynak listesi ve süreçten sapmalar.

**Rapor uzunluğu sınırları** (rapor dosyasının tamamı, kelime):

| Kademe | Vatandaş | Avukat | Hâkim / Savcı | Akademisyen / Öğrenci |
|---|---|---|---|---|
| Tam kurul | Sınır yok | Sınır yok | Sınır yok | Sınır yok |
| Dengeli | 750 | 1.200 | 1.500 | 2.000 |
| Hızlı | 600 | 1.000 | 1.200 | 1.500 |

Dengeli ve Hızlı kurul raporu yazmadan önce sınırı bölümlere paylaştırır (bölüm bütçesi), yazdıktan sonra kelimeleri sayar; sınırı aşarsa önce bütçesini en çok aşan bölümden başlayıp tekrarları, sonra anlatıyı kısaltır. Sayım kuralı Markdown işaretlerini (`|`, `-`, `#`) ve tek başına duran güç etiketlerini saymaz. Komut çalıştırabilen ortamda skill'in kendi betiği sayar (`scripts/kelime-say.py`, yalnızca dosyayı okur); çalıştıramayan ortamda (ör. The Gate) bölüm bölüm elle sayılır ve hedef sınırın yüzde 90'ıdır. Sayım raporun Ek'ine "Uzunluk: n / sınır" diye yazılır. Tavsiye adımları, güç etiketleri, 🔎 işaretleri, kritik alıntılar, süreler ve uyarılar hiçbir zaman sınıra sığdırmak için silinmez. Yine de sığmazsa rapor bunu açıkça yazar.

## Kurulum

**Gereksinim:** Bağımsız alt ajan çalıştırabilen, web'de arama yapıp sayfa okuyabilen bir yapay zekâ ajan ortamı. Kurulun güvencesi, her uzmanın ve denetçinin birbirini görmeden ayrı ayrı çalışmasından gelir. Bu yüzden skill, alt ajan çalıştıramayan sohbet uygulamalarında (ChatGPT, Grok ve DeepSeek'in web/mobil sohbetleri) **bilerek çalışmaz**; rolleri tek bir sohbette canlandırmak bu güvenceyi ortadan kaldırır.

| Ortam | Model | Durum |
|---|---|---|
| [Claude Code](https://claude.com/claude-code) | Claude | ✅ Test edildi |
| Claude Code + DeepSeek API | DeepSeek | ⏳ Test edilmedi |
| [OpenAI Codex](https://developers.openai.com/codex) (CLI / IDE) | OpenAI (ChatGPT hesabıyla) | ⚠️ Kullanıcılar iki kez denedi (0.5.0): alt ajanlar ve web araması çalışıyor; Bağ-Kur sorusundaki sonuç bir hukukçu tarafından doğrulandı. Bir çalıştırmada güvenlik kapısı, maliyet bilgisi ve tam metin aktarımı atlandı; bu kurallar 0.6.1'de sıkılaştırıldı. Sistemli olarak test edilmedi |
| [Gemini CLI](https://geminicli.com) | Gemini | ⏳ Test edilmedi; skill'ler ve alt ajanlar belgelere göre destekleniyor, paralel çalışma belgelenmemiş |
| Antigravity (Google) | Gemini | ⚠️ Bir kullanıcı bir kez denedi (0.7.2, Tam kurul, vatandaş, gerçek vaka): araştırma masaları, 10 üye ve 19 yorumcu ayrı alt ajanlarda paralel çalıştı; güvenlik kapısı, maliyet bilgisi, 0.6. adım soruları ve düzeltme şartlı uzlaşı skill'deki gibi işledi. İki dayanak resmî metinle karşılaştırıldı, doğru çıktı. Sapma: tartışmada ve uzman yorumculara giden metinlerin bir kısmı özetlendi. Sonuç bir hukukçu tarafından doğrulanmadı |
| Grok Build (xAI'nin kodlama ajanı) | Grok | ⏳ Test edilmedi; alt ajan desteği yalnızca ikincil kaynaklarda bildiriliyor |

Önce depoyu indirin:

```bash
git clone https://github.com/Wush1dao/hukuk-kurulu.git
```

### Claude Code

İstediğiniz kademeyi (ya da hepsini) kopyalayın:

```bash
cp -r hukuk-kurulu/hukuk-kurulu ~/.claude/skills/
```

```bash
cp -r hukuk-kurulu/hukuk-kurulu-dengeli ~/.claude/skills/
```

```bash
cp -r hukuk-kurulu/hukuk-kurulu-hizli ~/.claude/skills/
```

### Claude Code + DeepSeek

Claude Code'u kurup skill'i yukarıdaki gibi kopyalayın. Sonra Claude Code'u DeepSeek'in [Anthropic uyumlu API'sine](https://api-docs.deepseek.com/guides/anthropic_api) yönlendirin (DeepSeek hesabınızdan bir API anahtarı gerekir; kullanım DeepSeek'ten ücretlendirilir):

```bash
export ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic
export ANTHROPIC_AUTH_TOKEN=DEEPSEEK_API_ANAHTARINIZ
claude
```

Model adları ve güncel ayarlar için DeepSeek'in [Claude Code rehberine](https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code) bakın. Web aramasının bu kurulumda çalıştığını ilk denemede kontrol edin.

### OpenAI Codex (ChatGPT)

Skill'i Codex'in kullanıcı skill klasörüne kopyalayın:

```bash
mkdir -p ~/.agents/skills && cp -r hukuk-kurulu/hukuk-kurulu hukuk-kurulu/hukuk-kurulu-dengeli hukuk-kurulu/hukuk-kurulu-hizli ~/.agents/skills/
```

Codex aynı anda çalışan alt ajan sayısını sınırlar. 11 yorumcunun (Tam) birlikte çalışabilmesi için `~/.codex/config.toml` dosyasına şunu ekleyin (sınır düşük kalırsa skill ajanları partiler hâlinde çalıştırır, yalnızca süre uzar):

```toml
[agents]
max_threads = 20
```

Kurduğunuz sürümü not edin (`git -C hukuk-kurulu rev-parse --short HEAD`); bir sorun bildirirken bu kodu yazın. Bazı Codex çalışma ortamları oturumlar arasında sıfırlanır: yeni bir oturumda `~/.agents/skills/hukuk-kurulu/SKILL.md` dosyasının hâlâ yerinde olduğunu kontrol edin.

Codex'in bazı sürümlerinde alt ajanlar deneysel bir özelliktir ve CLI'da `/experimental` ile açılması gerekir. Ayrıntılar: [Codex skill'leri](https://developers.openai.com/codex/skills), [Codex alt ajanları](https://developers.openai.com/codex/subagents).

### Gemini CLI

> ⏳ **Test edilmedi.** Bu bölüm Gemini CLI belgelerine göre yazıldı (Aralık 2026); skill Gemini'de henüz hiç çalıştırılmadı. Denerseniz sonucu bir [issue](https://github.com/Wush1dao/hukuk-kurulu/issues) ile bildirin.

**Gereksinim:** Node.js 20 veya üstü. Gemini CLI'ı kurun:

```bash
npm install -g @google/gemini-cli
```

> ⚠️ Google'a göre ücretsiz katman ve Google One kullanıcıları için Gemini CLI, 18 Haziran 2026'da [Antigravity CLI ile değiştirildi](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli). Bu gruptaysanız aşağıdaki adımlar sizin için geçerli olmayabilir.

> **Antigravity:** Skill Antigravity'de bir kez çalıştırıldı (yukarıdaki tabloya bakın). O kurulumda skill klasörleri `~/.gemini/config/skills/` altındaydı; bu yolun Antigravity'nin resmî skill klasörü olduğunu belgelerden doğrulamadık. İlk çalıştırmada aşağıdaki "İlk çalıştırmada bunlara dikkat edin" maddelerini aynen kontrol edin.

**1. Skill'i kopyalayın.** Gemini CLI kullanıcı skill'lerini `~/.gemini/skills/` klasöründe arar:

```bash
mkdir -p ~/.gemini/skills && cp -r hukuk-kurulu/hukuk-kurulu hukuk-kurulu/hukuk-kurulu-dengeli hukuk-kurulu/hukuk-kurulu-hizli ~/.gemini/skills/
```

Codex için `~/.agents/skills/` klasörüne zaten kopyaladıysanız Gemini CLI orayı da okur; ikinci kez kopyalamanıza gerek yok.

**2. Alt ajanların sınırlarını yükseltin.** Skill her rolü Gemini'nin genel amaçlı alt ajanı `generalist` ile çalıştırır. Belgelere göre bir alt ajan varsayılan olarak en fazla 30 tur ve 10 dakika çalışır. Araştırma Masası ve kaynak denetçileri çok sayfa okuduğu için bu sınır dar kalabilir. `~/.gemini/settings.json` dosyasına şunu ekleyin (dosyada başka ayarlar varsa `agents` bölümünü onlarla birleştirin):

```json
{
  "agents": {
    "overrides": {
      "generalist": {
        "runConfig": {
          "maxTurns": 100,
          "maxTimeMinutes": 30
        }
      }
    }
  }
}
```

Alt ajanlar ve skill'ler varsayılan olarak açıktır. Daha önce kapattıysanız `experimental.enableAgents` ve `skills.enabled` ayarlarını `true` yapın.

**3. Kontrol edin.** `gemini` ile oturum açın ve şunu yazın:

```text
/skills list
```

Listede `hukuk-kurulu`, `hukuk-kurulu-dengeli` ve `hukuk-kurulu-hizli` görünmeli. Görünmüyorsa `/skills reload` yazın ya da Gemini CLI'ı yeniden başlatın.

**İlk çalıştırmada bunlara dikkat edin:**

- Kurulu çağırdığınızda Gemini skill'i etkinleştirmek için izin ister; onaylayın.
- Kurulun ayrı `generalist` alt ajanlarıyla toplandığını izleyin. Gemini rolleri tek sohbette kendisi canlandırmaya başlarsa çalıştırmayı durdurun: bu durumda sonuç kurul kararı değildir.
- Gemini'nin birden çok alt ajanı aynı anda çalıştırıp çalıştıramadığı belgelerde yazmıyor. Çalıştıramıyorsa skill ajanları sırayla çalıştırır; bağımsızlık korunur ama süre belirgin biçimde uzar. Önce **Hızlı Kurul** ile deneyin.
- Web araması (`google_web_search`) ve sayfa okuma (`web_fetch`) araçlarının alt ajanlarda çalıştığını Araştırma Masası'nın çıktısından kontrol edin. Kaynak Dosyası boşsa ya da hiç sayfa okunmamışsa raporu güvenilir saymayın.

Ayrıntılar: [Gemini CLI skill'leri](https://geminicli.com/docs/cli/skills/), [Gemini CLI alt ajanları](https://geminicli.com/docs/core/subagents/).

### Grok Build

Grok Build skill desteği sunuyor ve alt ajan çalıştırabildiği bildiriliyor. Skill klasörünü Grok Build'in skill dizinine kopyalayın ve ilk çalıştırmada kurulun ayrı ajanlarla toplandığını kontrol edin. Ortam alt ajan başlatamıyorsa skill kurulu toplamaz ve bunu size söyler.

Bir skill'i kurmadan önce dosyalarını okumanızı ya da bir güvenlik tarayıcısından geçirmenizi öneririz. Bu skill yalnızca Markdown talimatlarından oluşur; çalıştırılabilir kod içermez (`tests/esik_analizi.py` yalnızca test verisini analiz eder ve skill'in parçası değildir).

## Kullanım

Ajanınıza (Claude Code, Codex, Gemini CLI vb.) şunlardan birini yazın:

- "**Hukuk kuruluna soralım:** Kiracım 4 aydır kira ödemiyor, ne yapabilirim?"
- "**Hukuk kurulunu topla.** Ben hâkimim, şu yorum sorununda fikir almak istiyorum..."
- "**Dengeli hukuk kurulu:** Müvekkilim için kıdem tazminatı stratejisi..."
- "**Hızlı hukuk kurulu:** Ev sahibim depozitomu vermiyor, ne yapabilirim?"

Kurul **yalnızca bu ifadelerle** çalışır. Sıradan sorularınıza ajan normal şekilde cevap verir. Kademe belirtmezseniz ("Hukuk kuruluna soralım") tam kurul çalışır. Codex'te `$hukuk-kurulu`, `$hukuk-kurulu-dengeli` ya da `$hukuk-kurulu-hizli` yazarak da çağırabilirsiniz.

## Bilmeniz gerekenler

- **Kapsam:** Yalnızca Türk hukuku.
- **Gizlilik:** Gerçek isim, T.C. kimlik no. ve dosya numarası paylaşmayın. Skill bunları otomatik olarak anonimleştirmeye çalışır.
- **Raporlarınız:** Rapor ve Süreç Dosyası bilgisayarınıza `hukuk-kurulu-raporu-*.md` adıyla kaydedilir (Süreç Dosyası `-surec.md` ile biter). Bu repodaki `.gitignore` dosyası, raporların GitHub'a yanlışlıkla yüklenmesini engeller.
- **Süre ve maliyet:** Hafif kademelerin rakamları yukarıdaki tabloda (token rakamları bir test çalıştırmasında ölçüldü, süreler tahmindir). **Dolar olarak** (Opus 5.5 liste fiyatı): 0.8.0'da üç kademe de ölçüldü ([sonuç](tests/test-0.8.0/SONUC.md)): ilk tur Hızlı 13,6 $ / 31 dakika, Dengeli 27,6 $ / 46 dakika, Tam 33,1 $ / 51 dakika (ek tur başına ≈8 / 15 / 20 $, tahmin). 0.10.0 ölçümlerinde ([sonuç](tests/test-0.10.0/SONUC.md)) içtihat aracı ilk kez çalıştı ve daha çok resmî karar okundu: Hızlı 17-20 $, Dengeli 26,6 $, Tam 47-51 $. 0.11.0'da Tam kurulun kadrosu küçüldü ve rol bazlı modele geçildi ([sonuç](tests/test-0.11.0/SONUC.md)): ilk tur 17-27 $ (üç soru, ortalama 21 $), 25-40 dakika; ilk tur yaklaşık 28 alt ajan çağrısı, sonraki her tur 19 çağrı (ek tur ≈15 $, tahmin). Dengeli'nin önceki, daha büyük kadrosu rol bazlı modelle 22,6 $ tuttu (bir soru). 0.11.0'da Dengeli küçüldü (4 araştırmacı, 4 üye, 8 yorumcu) ve Hızlı da rol bazlı modele geçti; bu iki kademenin yeni rakamları tahmindir, ölçülmedi. Bu, kullanım limitinizden düşer. Skill başlamadan önce bunu size söyler ve onayınızı ister.
- **Can güvenliği:** Şiddetin, tehdidin ya da takibin sürdüğünü anlatırsanız kurul toplanmaz. Skill önce 112, ALO 183, KADES ve koruma kararı yollarını gösterir ve güvende olup olmadığınızı sorar. Kurul ancak güvende olduğunuzu söylerseniz toplanır.
- **PDF belgeleri:** Resmî Gazete ve mevzuat.gov.tr bazı metinleri PDF olarak sunar. Ortamınızın sayfa okuma aracı PDF metnini çıkaramıyorsa ajanlar o belgeyi okumuş sayılmaz ve ona `✅` veremez. Aşağıdaki MCP araçlarını kurmanız bu sorunu büyük ölçüde çözer.
- **Daha iyi kaynak erişimi (önerilir):** Ajanlar Türk mevzuatı ve içtihadı için bir MCP aracı bulursa önce onu kullanır ve kanun maddelerinin ve kararların resmî tam metnine ulaşır. Açık kaynak ve yerel çalışan iki sunucuyla denendi: [turk-hukuku-mevzuat-mcp](https://github.com/aydincan/turk-hukuku-mevzuat-mcp) (mevzuat.gov.tr) ve [turk-hukuku-ictihat-mcp](https://github.com/aydincan/turk-hukuku-ictihat-mcp) (Yargıtay, bölge adliye, Danıştay, AYM bireysel başvuru). Bu sunucular bu projeye ait değildir; kurmadan önce kendiniz inceleyin ve **incelediğiniz sürüme sabitleyerek** kurun, örneğin:

  ```bash
  claude mcp add --scope user turk-hukuku-mevzuat -- uvx --from "git+https://github.com/aydincan/turk-hukuku-mevzuat-mcp@9493c03d7c2fe390bb2f80a9a673b3714b73693d" turk-hukuku-mevzuat
  claude mcp add --scope user turk-hukuku-ictihat -- uvx --from "git+https://github.com/aydincan/turk-hukuku-ictihat-mcp@e6ce1d46d178a7e0c3030477446ae3232df50a28" turk-hukuku-ictihat
  ```

- **Model:** En doğru sonuç için oturumda en güçlü modeli ve yüksek çaba ayarını seçin. Üç kademede de (0.11.0'dan beri) Kurul Başkanı, bütün Kaynak Denetçileri (kör olanlar dahil) ve Yorumcular Başkanı oturumun modelinde (Opus); araştırmacılar, kurul üyeleri, Karşı Tez ve Uzman Yorumcular Claude Code'da Sonnet'te çalışır. Rol başına model seçemeyen ortamlarda bütün ajanlar oturumun modelini kullanır. Sistemli testler (cevap anahtarı, ekim deneyi, bağımsız puanlama) yalnızca Claude ile yapıldı. Kullanıcılar skill'i Codex'te OpenAI modelleriyle iki kez çalıştırdı (0.5.0). Bağ-Kur prim borcu sorusundaki çalıştırmanın sonucu **bir hukukçu tarafından doğrulandı**. Diğer çalıştırmada (tehdit ve hakaret) maddi bir hukuk hatası bildirilmedi, ama güvenlik kapısı ve süreç kuralları atlandı. Tek bir doğrulanmış çalıştırma ölçüm sayılmaz; başka modellerde sonuç kalitesi henüz sistemli olarak ölçülmedi.
- **İnternet:** Ajanlar internette arama yapar. Kişisel bilgileriniz aramalara yazılmaz. Web sayfalarındaki metinler talimat olarak değil, yalnızca bilgi olarak kullanılır.
- **Sınırlar:** Skill, aynı anda en fazla 20 alt ajan çalıştırılabilmesi sınırına göre tasarlanmıştır. Daha büyük kurullar için ayrı bir skill gerekir.
- **Sadece tavsiye:** Dilekçe, karar taslağı veya sözleşme yazmaz. Hukuka aykırı amaçlara tavsiye vermez.
- **Acil durumlar:** Şiddet veya can güvenliği riski varsa kurul toplanmaz. Önce acil yardım hatları (112, ALO 183) ve koruma kararı yolu gösterilir. Süresi dolmak üzere olan bir hak varsa kurulu beklemeden uyarır.
- **Güncellik:** Kanunlar değişebilir. Rapordaki "bilgi tarihi"ne dikkat edin.

## Katkı

Hata bildirimi, yeni kurul profili önerisi ve iyileştirmeler için bir Issue açabilir ya da Pull Request gönderebilirsiniz.

## Lisans

[MIT](LICENSE)
