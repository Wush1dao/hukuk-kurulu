# Rapor Şablonu

Raporu aşağıdaki sırayla yaz. Köşeli parantezleri doldur. Profilde yer alan bir bölüm boş kalırsa çıkarma, "Yok" yaz. Hukukçu olmayan vatandaş için sade dil kullan, terimleri parantez içinde açıkla.

## Rapor profilleri

Her kullanıcı aynı kurul sürecinden geçer, ama rapor ona göre yazılır. ● = tam yazılır, ◐ = kısa yazılır (en fazla 5 madde ya da tablo), ○ = rapora girmez, ayrı **Süreç Dosyası**'na yazılır (aşağıda).

**İki dosya yazılır:**
1. **Rapor** (`hukuk-kurulu-raporu-YYYY-AA-GG-[kısa-konu].md`): kullanıcının okuyup karar vereceği metin. Aşağıdaki kelime sınırına uyar.
2. **Süreç Dosyası** (`hukuk-kurulu-raporu-YYYY-AA-GG-[kısa-konu]-surec.md`): kurul sürecinin tamamı. Kim neyi savundu, turlar, yorumcu tablosu, Yorumcular Başkanı'nın duyurusu, uyuşmazlıklar, Kaynak Dosyası'nın kaynak listesi ve süreçten sapmalar. Kelime sınırı yoktur; ama bilgiyi tekrar etme ve yeni hukuki değerlendirme ekleme. Raporun Ek'i bu dosyaya bağlantı verir.

| Bölüm | Vatandaş | Avukat | Hâkim / Savcı | Akademisyen / Öğrenci |
|---|---|---|---|---|
| Özet (Dengeli ve Hızlı'da en fazla 200 kelime; vatandaşta Kısa Cevap kutusu) | ● | ● | ● | ● |
| 1. Kurul Başkanı'nın Duyurusu | ● (sade) | ● | ● (değerlendirme dili) | ● |
| 2. Soru ve Olay | ◐ | ● | ● | ● |
| 3. Hukuki Analiz | ◐ | ● | ● | ● |
| 3a. Yorum Seçenekleri tablosu | ○ | ◐ | ● | ● |
| 3b. Tavsiye Adımları ve Dayanakları | ● | ● | ● | ● |
| 3c. Karşı tarafın muhtemel savunmaları | ○ | ● | ◐ | ○ |
| 3d. Süreler ve usul takvimi | ◐ | ● | ● | ◐ |
| 3e. Öğretideki tartışma ve kaynakça | ○ | ○ | ◐ | ● |
| 3f. Hukuki Harita (kesişen alanlar) | ◐ | ● | ● | ● |
| 4. Kurul Üyeleri: Kim Neyi Savundu | ○ | ○ | ○ | ◐ |
| 5. Kararın Geçtiği Aşamalar | ○ | ○ | ○ | ◐ |
| 6. Yorumcular Başkanı'nın Duyurusu | ○ | ○ | ○ | ◐ |
| 7. Uyuşmazlıklar ve Sebepleri | ◐ | ◐ | ◐ | ● |
| 8. Gerçek Nihai Karar Nasıl Verildi | ○ | ○ | ○ | ◐ |
| 9. Riskler ve Çekinceler | ● | ● | ● | ● |
| Terimler Sözlüğü | ● | ○ | ○ | ○ |
| Ek: Kurul Süreci (özet + Süreç Dosyası bağlantısı) | ● | ● | ● | ● |

## Uzunluk sınırları

Kelime sınırı **yalnızca Dengeli ve Hızlı kademelerde** vardır. **Tam kurulda kelime sınırı yoktur:** rapor, kararın gerektirdiği kadar ayrıntılı yazılır; yine de Özet'le başlar, aynı bilgiyi tekrar etmez ve kurul sürecini Süreç Dosyası'na koyar.

Sınır, **rapor dosyasının tamamı** için geçerlidir: başlık, Özet / Kısa Cevap, gövde, tablolar, alıntılar, Terimler Sözlüğü ve Ek dahil. Süreç Dosyası bu sayıya girmez.

**Kelime nedir (sayım kuralı):** Boşlukla ayrılan ve içinde en az bir harf ya da rakam bulunan her parça bir kelimedir. "4.000", "TBK", "m. 227" (iki kelime), bağlantının görünen adı ve tablo hücrelerindeki her kelime sayılır. **Sayılmayanlar:** tek başına duran Markdown işaretleri (`|`, `-`, `#`, `*`, `>`), tablo ayraç satırı (`|---|---|`) ve tek başına duran güç etiketleri (✅ 🟡 ⚠️ ⚔️ 🔎). `wc -w` bu işaretleri de saydığı için aynı raporda yaklaşık yüzde 15–20 daha yüksek çıkar; bu yüzden ölçü `wc -w` değil, bu kuraldır.

**Bölüm bütçesi (yazmaya başlamadan önce):** Raporu yazmadan önce sınırı bölümlere böl ve her bölümü kendi payına göre yaz. Sonradan kısaltmak, baştan sığdırmaktan zordur. Varsayılan paylar (profilin sınırına uygulanır; bölüm yoksa payı Tavsiye Adımları'na ekle):

| Bölüm | Pay |
|---|---|
| Başlık bilgileri + Özet / Kısa Cevap | %25 (Özet en fazla 200 kelime) |
| Tavsiye Adımları tablosu | %30 |
| Süreler + Hukuki Harita | %15 |
| Hukuki Analiz, Yorum Seçenekleri, Soru ve Olay, Çelişkiler | %15 |
| Riskler, Terimler Sözlüğü | %5 |
| Ek: Kurul Süreci | %10 (en fazla 120 kelime) |

| Kademe | Vatandaş | Avukat | Hâkim / Savcı | Akademisyen / Öğrenci |
|---|---|---|---|---|
| Tam kurul (`hukuk-kurulu`) | Sınır yok | Sınır yok | Sınır yok | Sınır yok |
| Dengeli (`hukuk-kurulu-dengeli`) | **750** | **1.200** | **1.500** | **2.000** |
| Hızlı (`hukuk-kurulu-hizli`) | **600** | **1.000** | **1.200** | **1.500** |

Bölüm sınırları (yalnızca Dengeli ve Hızlı; Tam kurulda bölüm sınırı yoktur, Özet'in beş maddesi ve tablo düzeni yine kullanılır):
- **Özet:** en fazla 200 kelime. Vatandaşta Kısa Cevap kutusu: en fazla 6 satır, her satır en fazla 25 kelime.
- **Tavsiye Adımları tablosu:** en fazla 8 adım. ✅ alıntıları en fazla 30 kelime; alıntı kısaltılırsa da kaynakta **birebir geçen** bir parça olmalıdır, kelime eklenmez.
- **Yorum Seçenekleri tablosu:** en fazla 4 satır.
- **Süreler tablosu:** en fazla 6 satır. **Hukuki Harita:** en fazla 4 satır; vatandaşta en fazla 3 kısa madde.
- **Terimler Sözlüğü:** Dengeli'de en fazla 10, Hızlı'da 8 terim; her açıklama tek cümle.
- **Ek: Kurul Süreci:** en fazla 120 kelime (Tam kurulda da kısa tutulur, ama sınırı yoktur). Şunları tek satırla söyler: kaç tur, Son Yorum ve sayılar, karşı tezin özü ve Başkan'ın cevabı, uyuşmazlık varsa özü, süreçten sapma varsa özü. Son satırı: "Kurulun tam süreci: [Süreç Dosyası'nın adı]".

**Özet bölümü (her profilde, raporun en başında):** (1) Sonuç tek cümle; kullanıcının öncülü yanlışsa ilk cümle bunu söyler. (2) İlk somut adım. (3) Kaçırılmaması gereken süre ve başlangıç olayı. (4) Kesinleşmemiş ya da tartışmalı noktalar (⚔️ / 🔎) tek satırda. (5) En büyük risk. Okuyucu yalnızca bu bölümü okusa bile doğru karar verebilmelidir.

**Numaralandırma ve okunurluk:** Rapora giren bölümleri 1'den başlayarak sırayla yeniden numarala; Süreç Dosyası'na giden bölümler yüzünden numara atlatma. Kısaltmayı (İBK, BAM, KDAE vb.) ilk geçtiği yerde açık yaz. Güç etiketlerini (✅ 🟡 ⚠️ ⚔️ 🔎) yalnızca Tavsiye Adımları tablosunun "Güç" sütununda ve 🔎 için adımın sonunda kullan; Özet'te ve anlatıda sembol yerine kelime kullan ("resmî kaynakla doğrulandı", "doğrulanamadı"). Bir tablo hücresine en fazla bir alıntı koy; iç içe liste ya da ikinci tablo yazma.

**Kısalık kuralı:** Sınır bir üst sınırdır, hedef değildir; Tam kurulda sınır yoktur ama tekrar etmeme kuralı orada da geçerlidir. Aynı bilgiyi iki bölümde tekrar etme; dayanakları tavsiye tablosunda bir kez göster. Analiz anlatısını madde ve tabloya çevir. Kaynak tartışmasının ayrıntısı Süreç Dosyası'na gider.

### Uzunluk denetimi (yalnızca Dengeli ve Hızlı; raporu yazdıktan sonra, kullanıcıya göstermeden önce)

1. **Say.** Rapor dosyasının kelimelerini yukarıdaki sayım kuralıyla say. Tahmin etme; "≈" ile yuvarlama.
   - **Ortam komut çalıştırabiliyorsa:** skill klasöründeki betiği kullan: `python3 -I [skill klasörü]/scripts/kelime-say.py [rapor dosyası] --kademe [hizli|dengeli] --profil [vatandas|avukat|hakim|akademisyen]`. Betik bölüm bölüm sayar, Özet ve Ek'in bölüm sınırını da denetler ve sınırı aşan raporda "SINIRI AŞIYOR" yazar. `wc -w` kullanma.
   - **Komut çalıştıramıyorsa (elle sayım):** her bölümü ayrı say; bir bölümde satır satır say ve her satırın sayısını yaz, sonra topla. Tablolarda hücre hücre say. Bölüm sayılarını Süreç Dosyası'na küçük bir tablo olarak yaz (bölüm, sayı, bütçe). **Güvenlik payı:** elle sayımda hedef, sınırın **yüzde 90'ıdır** (Hızlı vatandaşta 540, Dengeli avukatta 1.080 gibi); elle sayım bu payı aşıyorsa sınırı aşıyor say ve 2. adıma geç.
2. **Sınırı aşıyorsa kısalt.** Önce bütçesini en çok aşan bölümden başla. Şu sırayla ve her adımdan sonra yeniden say:
   (a) Tekrarları sil (aynı dayanak, aynı uyarı, aynı sonuç iki yerde geçiyorsa birini bırak).
   (b) Hukuki Analiz ve Soru ve Olay anlatısını maddelere indir; olayı yeniden anlatma, Çerçeve Metni'ne gönderme yap.
   (c) Yalnızca destekleyici olan (sonucu değiştirmeyen) 🟡 ve ⚠️ dayanakların ayrıntısını Süreç Dosyası'na taşı; tabloda kısa adı ve güç etiketi kalsın.
   (d) Alıntıları 30 kelimeye indir (birebir kalarak).
   (e) ◐ bölümleri 3 maddeye indir.
   (f) Tablo hücrelerini kısalt: Dayanak hücresinde yalnızca künye ve bağlantı kalsın; açıklama, aynı satırın Adım ya da Alıntı hücresinde zaten varsa silinsin.
3. **Asla kısaltılmayacaklar:** Özet / Kısa Cevap'ın beş (altı) maddesi; kullanıcının öncülü yanlışsa onu düzelten cümle **ve neden yanlış olduğunun dayanağı** (hangi kanun, karar ya da bağlayıcılık kuralı); sonucu belirleyen her dayanağın neden geçerli olduğu (ör. bir içtihadı birleştirme kararının bağlayıcılığı); her tavsiye adımı ve güç etiketi; 🔎 işaretleri; kritik adımların ✅ alıntısı; süre, sürenin başladığı olay ve kontrol edilecek belge; ⚔️ çelişkiler (en az tek satır); can güvenliği, acil süre ve son kontroldeki kaynak uyarıları; "Uzlaşı sağlanamadı" etiketi; raporun sonundaki "bağlayıcı değildir" notu. **Doğruluk kısalıktan önce gelir:** bir uyarıyı ya da çekinceyi sınıra sığdırmak için silme.
4. **Hâlâ aşıyorsa** raporu öyle bırak ve Ek'teki sapma satırına yaz: "Uzunluk: [n] / [sınır] kelime; aşma nedeni: [kısaltılamayan bölüm]". Bunu gizleme. "Tablo kısaltılamaz" tek başına aşma nedeni değildir: önce (f) uygulanır; aşma nedeni, 3. adımdaki listeden hangi maddenin kısaltılamadığını söyler.
5. **Sayımı kaydet.** Ek'in son satırından önce tek satır yaz: "Uzunluk: [n] / [sınır] kelime ([betikle / elle] sayıldı)". Elle sayımda yuvarlak ya da "yaklaşık" bir sayı yazma; bölüm sayılarının toplamını yaz.

**Kullanıcının istediği dört bilgi her profilde bulunur:** kararın geçtiği aşamalar, hangi ajanın neyi savunduğu, Yorumcular Başkanı'nın duyurusu ve uyuşmazlıkların sebepleri. Bunların özeti raporun Ek'inde, tamamı Süreç Dosyası'ndadır. Kullanıcının önce ne yapacağını görmesi gerekir.

```markdown
# Hukuk Kurulu Raporu: [kısa konu]

> [Varsa: 6. adımda kararın özünü etkileyen kaynak uyarısı]

**Kullanıcı tipi:** [tip] · **Hukuk alanı:** [alan] · **Tarih:** [YYYY-AA-GG]
**Bilgi tarihi:** [kaynak doğrulamanın yapıldığı gün] · Doğrulanamayan konularda bilgi eski olabilir.
**Sonuç:** ✅ Uzlaşı sağlandı ([n]. turda) / ✅ Uzlaşı sağlandı ([n]. turda, zorunlu düzeltmeyle) / ⚠️ Uzlaşı sağlanamadı (5 tur)

[YALNIZCA hukukçu olmayan vatandaş için: beş satır; bilinmeyen kritik olgu varsa altıncı satır "Önce öğrenmeniz gereken". Bundan fazla satır yok.]
> **Kısa Cevap**
> - **Ne yapmalısınız:** [tek cümle]
> - **İlk adım:** [bugün/bu hafta yapılacak tek şey]
> - **Süre:** [kaçırılmaması gereken süre veya "Belirgin bir süre yok"]
> - **Kime başvurmalı:** [avukat / baro adli yardım / arabulucu / tüketici hakem heyeti / mahkeme...]
> - **Risk:** [düşük / orta / yüksek + yarım cümle neden]
> - **Önce öğrenmeniz gereken:** [varsa: sonucu değiştiren ama bilinmeyen olgu ve hangi belgeden bakılacağı; yoksa bu satırı çıkar]
>
> [Resmî kaynağı olmayan adım varsa: "🔎 işaretli adımları uygulamadan önce bir avukata doğrulatın."]

[Hukukçu profillerinde (avukat, hâkim/savcı, akademisyen), Kısa Cevap yerine; Dengeli ve Hızlı'da en fazla 200 kelime:]
> **Özet**
> - **Sonuç:** [tek cümle; kullanıcının öncülü yanlışsa önce bunu söyle]
> - **İlk somut adım:** [tek cümle]
> - **Süre:** [kaçırılmaması gereken süre + başlangıç olayı, ya da "Belirgin bir süre yok"]
> - **Kesinleşmemiş / tartışmalı:** [⚔️ / 🔎 noktalar tek satırda, yoksa "Yok"]
> - **En büyük risk:** [yarım cümle]

---

## 1. Kurul Başkanı'nın Duyurusu
[Kurul Başkanı'nın ağzından, kesinleşen Nihai Karar: 3-6 cümle, net tavsiye]

**İlk somut adım:** [tek adım]
**Kaçırılmaması gereken süre:** [varsa, ⚠️/✅ işaretli]

## 2. Soru ve Olay (anonim)
[Çerçeve Metni: olay, soru, varsayımlar]

## 3. Hukuki Analiz
[Uygulanacak kurallar, yorum sorunları, olaya uygulama. Kurulun ortak bulguları]

### Yorum Seçenekleri [hâkim/savcı ve akademisyende tam; avukatta kısa]
| Yorum | Dayanağı (kaynak + güç) | Yerleşik içtihat / azınlık / öğreti | Bu yorumla varılan sonuç |
|---|---|---|---|
| [yorum] | [kaynak + etiket] | [hangisi] | [sonuç] |

**Kurulun en güçlü bulduğu yorum:** [hangisi ve neden]. [Yargı mensubu için:] *Bu bir değerlendirmedir; takdir size aittir.*

### Karşı Tarafın Muhtemel Savunmaları [avukat]
[karşı tarafın en güçlü 3 argümanı ve her birine cevap]

### Süreler ve Usul Takvimi [avukat ve hâkimde tam; vatandaş ve akademisyende kısa; süre yoksa "Belirgin bir süre yok"]
| Ne için | Süre | Türü (hak düşürücü / zamanaşımı / usul süresi) | Hangi olaydan başlar | Kontrol edilecek belge | Dayanak ve güç |
|---|---|---|---|---|---|

### Öğretideki Tartışma ve Kaynakça [akademisyen]
[görüş ayrılıkları, yazarlar ancak gerçekten bulunduysa; bulunamadıysa "⚠️ Doğrulanamadı"]

### Hukuki Harita [avukat, hâkim, akademisyen; vatandaşta en fazla 3 sade madde: "Bu konu yalnızca X değil; Y yüzünden şu yol da var."]
**Ana alan:** [alan]
| Kesişen alan | Hüküm | Bu olaya neden uygulanır | Hangi yolla devreye girer | Emsal (okunduysa) | Güç |
|---|---|---|---|---|---|
[Kesişen alan yoksa: "Ana alanın dışında belirgin bir alan yok."]

### Tavsiye Adımları ve Dayanakları
| # | Tavsiye adımı | Dayanak | Alıntı (✅ için zorunlu) | Güç |
|---|---|---|---|---|
| 1 | ["Hemen:" / "[koşul] olursa:" gibi ne zaman yapılacağıyla başlayan adım, uygulanacak sırayla; resmî dayanağı yoksa sonuna "🔎 Avukata doğrulatın"; yargı mensubunda kritik adım resmî dayanaksızsa "🔎 Kesinleşmemiş"] | [kanun / karar + bağlantı] | ["kaynaktan birebir; Tam kurulda en fazla 40, Dengeli ve Hızlı'da 30 kelime"] | ✅ Resmî / 🟡 İkincil / ⚠️ Doğrulanamadı / ⚠️ Çıkarım / ⚔️ Çelişkili |

**Alıntı kontrolü:** [kritik adımların alıntıları son kontrolde kaynak sayfada doğrulandı mı: "n/m doğrulandı"; doğrulanamayanlar hangi etikete düşürüldü]

Süre içeren adımlarda sürenin başladığı olay (ör. tebliğ) ve kontrol edilecek belge yazılır. Takvim tarihleri "örnek" diye işaretlenir.

**Güç etiketleri:** ✅ Resmî (mevzuat ya da tam karar metni) · 🟡 İkincil (makale, hukuk bürosu yazısı, haber) · ⚠️ Doğrulanamadı · ⚠️ Çıkarım (kaynakta açıkça yazmıyor, kaynaktan varılan sonuç) · ⚔️ Kaynaklar çelişiyor · 🔄 Madde değişmiş (yürürlükteki hâli yazılır)

### Kaynakların Çeliştiği Noktalar
[⚔️ her çelişki için iki tarafın kaynağı ve kurulun hangisini neden esas aldığı. Yoksa "Yok."]

### Araştırma Masası'nın Tespit Ettiği Tuzaklar
[Bu konuda sık yapılan hatalar ve kararın bunlardan nasıl kaçındığı. Yoksa "Yok."]

[Bölüm 4, 5, 6 ve 8 Süreç Dosyası'na yazılır. Yalnızca akademisyen / öğrenci profilinde raporda da kısa (◐) hâlleri yer alır.]

## 4. Kurul Üyeleri: Kim Neyi Savundu, Neden?
| Üye | Savunduğu görüş | Neden | Süreçte değişti mi? |
|---|---|---|---|
| 1. [Unvan] | [tek cümle] | [ana gerekçe] | [Hayır / Tur n'de şöyle değişti...] |
| ... (10 üyenin hepsi) | | | |

**Zıt çiftlerin çatışması:**
- **[1] ↔ [2]:** [çatışmanın özü ve kim ağır bastı]
- ... (5 çift)

## 5. Kararın Geçtiği Aşamalar
| Tur | Nihai Karar (özet) | 19 Yorumcu (Katılıyorum / Kısmen / Katılmıyorum) · Uzman / Denetçi ayrımı | Son Yorum | Ne değişti |
|---|---|---|---|---|
| 0 | Araştırma Masaları A+B: [n] kaynak, [m] çelişki, [f] masalar arası fark, [k] tuzak | — | — | — |
| 1 | [özet] | [x / y / z] · [Uzman a/b/c · Denetçi d/e/f] | UYUMLU / UYUMSUZ | — |
| 2 | ... | ... | ... | [kurul hangi itiraz üzerine neyi değiştirdi] |
| [n] (Doğrulama Turu) | ... | ... | ... | [hangi kaynak bulgusu üzerine neyi değiştirdi; kurul kaynağı yetersiz bulduysa neden eski tavsiyede kaldı] |

## 6. Yorumcular Başkanı'nın Duyurusu
[Son turdaki Son Yorum: sonuç, sayılar, gerekçe, küçük çekinceler]

## 7. Uyuşmazlıklar ve Sebepleri
[Uyuşmazlık olmadıysa: "Kurul ile yorumcular ilk turda uzlaştı."]
[Olduysa her uyuşmazlık için:]
- **Tur [n] – İtiraz:** [itiraz] · **Kaynağı:** [hangi yorumcu grubu] · **Sebep:** [neden itiraz edildi] · **Kurulun cevabı:** [kabul / ret + neden]
- **Doğrulama Turu [n] – Bulgu:** [kaynak ne diyor] · **Kaynak ve gücü:** [bağlantı; resmî metin / tam karar / ikincil yazı] · **Etkilenen tavsiye adımı:** [hangisi] · **Kurulun cevabı:** [kabul / ret + neden]

## 8. Gerçek Nihai Karar Nasıl ve Neden Verildi?
[Hangi argümanlar belirleyici oldu, hangi görüşler neden reddedildi, yorumcu denetimi kararı nasıl şekillendirdi, Başkan çoğunluktan ayrıldıysa neden ayrıldı]
[Uzlaşı sağlanamadıysa: kurulun son görüşü ile yorumcuların son itirazı yan yana ve her birinin en güçlü gerekçesi]

## 9. Riskler ve Çekinceler
- [madde]
- [Varsa: web sayfalarında görülen şüpheli içerik (ajanlara yönelik talimat) notu]

[YALNIZCA hukukçu olmayan vatandaş için:]
## Terimler Sözlüğü
| Terim | Ne demek? |
|---|---|
| [terim] | [bir cümlelik sade açıklama] |

---
## Ek: Kurul Süreci (her profilde; Dengeli ve Hızlı'da en fazla 120 kelime)
- **Aşamalar ve Son Yorum:** [kaç tur; son Son Yorum ve sayılar; düzeltme ya da doğrulama turu olduysa tek satır]
- **Karşı tez:** [Karşı Tez Raportörü'nün tezi tek cümle + Başkan'ın cevabı]
- **Uyuşmazlıklar:** [varsa özü, yoksa "Yok"]
- **Süreçten sapmalar:** [6. adımdaki kontrol listesinde karşılanmayan her madde ve uzunluk aşımı; yoksa "Yok"]
- **Uzunluk** (yalnızca Dengeli ve Hızlı): [n] / [sınır] kelime ([betikle / elle] sayıldı)
- Kurulun tam süreci (kim neyi savundu, turlar, yorumcu tablosu, kaynak listesi): [Süreç Dosyası'nın adı]

---
*Bu rapor hukuki mütalaa veya bağlayıcı görüş değildir. Somut olayda bir avukata danışın. 🟡, ⚠️ ve ⚔️ işaretli dayanakları ve 🔎 işaretli adımları kullanmadan önce resmî kaynaklardan doğrulayın.*
[Yargı mensubu ise ekle: *Takdir ve vicdani kanaat tamamen size aittir.*]
```

## Süreç Dosyası şablonu

```markdown
# Hukuk Kurulu Süreç Dosyası: [kısa konu]
Rapor: [rapor dosyasının adı] · Kademe: [Tam / Dengeli / Hızlı] · Tarih: [YYYY-AA-GG]
Skill sürümü: [SKILL.md'deki "Sürüm:" satırı] · Ortam: [ör. Claude Code, Codex, Antigravity] · Model: [biliniyorsa]

## A. Çerçeve Metni (anonim)
## B. Kaynak Dosyası özeti
[kaynak listesi: her kaynak tek satır + güç etiketi; masalar arası farklar; tuzaklar]
## C. Kurul Üyeleri: Kim Neyi Savundu (yukarıdaki 4. bölüm)
## D. Kararın Geçtiği Aşamalar (5. bölüm)
## E. Yorumcular Başkanı'nın Duyurusu (6. bölüm)
## F. Uyuşmazlıklar ve Sebepleri (7. bölümün tam hâli)
## G. Gerçek Nihai Karar Nasıl Verildi (8. bölüm)
## H. Son kontrol ve alıntı doğrulaması
## I. Süreçten sapmalar
```
