# Rapor Şablonu

Raporu aşağıdaki sırayla yaz. Köşeli parantezleri doldur. Profilde yer alan bir bölüm boş kalırsa çıkarma, "Yok" yaz. Hukukçu olmayan vatandaş için sade dil kullan, terimleri parantez içinde açıkla.

## Rapor profilleri

Her kullanıcı aynı kurul sürecinden geçer, ama rapor ona göre yazılır. ● = tam yazılır, ◐ = kısa yazılır (en fazla 5 madde ya da tablo), ○ = rapora girmez, raporun sonundaki **Ek: Kurul Süreci**'ne kısa hâliyle konur.

| Bölüm | Vatandaş | Avukat | Hâkim / Savcı | Akademisyen / Öğrenci |
|---|---|---|---|---|
| Özet (en fazla 250 kelime; vatandaşta Kısa Cevap kutusu) | ● | ● | ● | ● |
| 1. Kurul Başkanı'nın Duyurusu | ● (sade) | ● | ● (değerlendirme dili) | ● |
| 2. Soru ve Olay | ◐ | ● | ● | ● |
| 3. Hukuki Analiz | ◐ | ● | ● | ● |
| 3a. Yorum Seçenekleri tablosu | ○ | ◐ | ● | ● |
| 3b. Tavsiye Adımları ve Dayanakları | ● | ● | ● | ● |
| 3c. Karşı tarafın muhtemel savunmaları | ○ | ● | ◐ | ○ |
| 3d. Usul takvimi | ◐ | ● | ◐ | ○ |
| 3e. Öğretideki tartışma ve kaynakça | ○ | ○ | ◐ | ● |
| 4. Kurul Üyeleri: Kim Neyi Savundu | ○ | ○ (Ek) | ◐ (Ek) | ● |
| 5. Kararın Geçtiği Aşamalar | ◐ | ◐ (Ek) | ◐ (Ek) | ● |
| 6. Yorumcular Başkanı'nın Duyurusu | ◐ | ◐ (Ek) | ◐ (Ek) | ● |
| 7. Uyuşmazlıklar ve Sebepleri | ◐ | ● | ● | ● |
| 8. Gerçek Nihai Karar Nasıl Verildi | ◐ | ◐ (Ek) | ◐ (Ek) | ● |
| 9. Riskler ve Çekinceler | ● | ● | ● | ● |
| Terimler Sözlüğü | ● | ○ | ○ | ○ |
| **Kelime bütçesi (gövde, Ek hariç)** | **en fazla 800** | **en fazla 1.500** | **en fazla 1.800** | **en fazla 2.500** |
| Ek: Kurul Süreci | en fazla 400 kelime | en fazla 500 kelime | en fazla 600 kelime | gövdede |

**Özet bölümü (her profilde, raporun en başında, en fazla 250 kelime):** (1) Sonuç tek cümle; kullanıcının öncülü yanlışsa ilk cümle bunu söyler. (2) İlk somut adım. (3) Kaçırılmaması gereken süre ve başlangıç olayı. (4) Kesinleşmemiş ya da tartışmalı noktalar (⚔️ / 🔎) tek satırda. (5) En büyük risk. Okuyucu yalnızca bu bölümü okusa bile doğru karar verebilmelidir.

**Kısalık kuralı:** Kelime bütçesi bir üst sınırdır, hedef değildir. Aynı bilgiyi iki bölümde tekrar etme; dayanakları tavsiye tablosunda bir kez göster. Kurul sürecinin ayrıntısı Ek'e gider.

**Kullanıcının istediği dört bilgi her profilde bulunur:** kararın geçtiği aşamalar, hangi ajanın neyi savunduğu, Yorumcular Başkanı'nın duyurusu ve uyuşmazlıkların sebepleri. Vatandaş profilinde bunlar raporun gövdesinde değil, sondaki Ek'te kısa olarak yer alır. Vatandaşın önce ne yapacağını görmesi gerekir.

```markdown
# Hukuk Kurulu Raporu: [kısa konu]

> [Varsa: 6. adımda kararın özünü etkileyen kaynak uyarısı]

**Kullanıcı tipi:** [tip] · **Hukuk alanı:** [alan] · **Tarih:** [YYYY-AA-GG]
**Bilgi tarihi:** [kaynak doğrulamanın yapıldığı gün] · Doğrulanamayan konularda bilgi eski olabilir.
**Sonuç:** ✅ Uzlaşı sağlandı ([n]. turda) / ⚠️ Uzlaşı sağlanamadı (10 tur)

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

[Hukukçu profillerinde (avukat, hâkim/savcı, akademisyen), Kısa Cevap yerine, en fazla 250 kelime:]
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

### Usul Takvimi [avukat; diğerlerinde kısa]
| Olay | Süre | Süre hangi olaydan başlar | Kontrol edilecek belge |
|---|---|---|---|

### Öğretideki Tartışma ve Kaynakça [akademisyen]
[görüş ayrılıkları, yazarlar ancak gerçekten bulunduysa; bulunamadıysa "⚠️ Doğrulanamadı"]

### Tavsiye Adımları ve Dayanakları
| # | Tavsiye adımı | Dayanak | Alıntı (✅ için zorunlu) | Güç |
|---|---|---|---|---|
| 1 | [adım; resmî dayanağı yoksa sonuna "🔎 Avukata doğrulatın"; yargı mensubunda kritik adım resmî dayanaksızsa "🔎 Kesinleşmemiş"] | [kanun / karar + bağlantı] | ["kaynaktan birebir, en fazla 40 kelime"] | ✅ Resmî / 🟡 İkincil / ⚠️ Doğrulanamadı / ⚠️ Çıkarım / ⚔️ Çelişkili |

**Alıntı kontrolü:** [kritik adımların alıntıları son kontrolde kaynak sayfada doğrulandı mı: "n/m doğrulandı"; doğrulanamayanlar hangi etikete düşürüldü]

Süre içeren adımlarda sürenin başladığı olay (ör. tebliğ) ve kontrol edilecek belge yazılır. Takvim tarihleri "örnek" diye işaretlenir.

**Güç etiketleri:** ✅ Resmî (mevzuat ya da tam karar metni) · 🟡 İkincil (makale, hukuk bürosu yazısı, haber) · ⚠️ Doğrulanamadı · ⚠️ Çıkarım (kaynakta açıkça yazmıyor, kaynaktan varılan sonuç) · ⚔️ Kaynaklar çelişiyor · 🔄 Madde değişmiş (yürürlükteki hâli yazılır)

### Kaynakların Çeliştiği Noktalar
[⚔️ her çelişki için iki tarafın kaynağı ve kurulun hangisini neden esas aldığı. Yoksa "Yok."]

### Araştırma Masası'nın Tespit Ettiği Tuzaklar
[Bu konuda sık yapılan hatalar ve kararın bunlardan nasıl kaçındığı. Yoksa "Yok."]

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
[Vatandaş profilinde:]
## Ek: Kurul Süreci (kısa)
- **Aşamalar:** [tur tur tek satır]
- **Kim neyi savundu:** [10 üye, her biri tek satır]
- **Yorumcular Başkanı'nın duyurusu:** [tek paragraf]
- **Uyuşmazlıklar ve sebepleri:** [varsa madde madde, yoksa "Yok"]
- **Karşı tez:** [Karşı Tez Raportörü'nün tezi tek cümle + Başkan'ın cevabı]
- **Süreçten sapmalar:** [6. adımdaki kontrol listesinde karşılanmayan her madde: özetlenen metin, atlanan adım, açılamayan kaynak, sınır aşımı... Yoksa "Yok"]

---
*Bu rapor hukuki mütalaa veya bağlayıcı görüş değildir. Somut olayda bir avukata danışın. 🟡, ⚠️ ve ⚔️ işaretli dayanakları ve 🔎 işaretli adımları kullanmadan önce resmî kaynaklardan doğrulayın.*
[Yargı mensubu ise ekle: *Takdir ve vicdani kanaat tamamen size aittir.*]
```
