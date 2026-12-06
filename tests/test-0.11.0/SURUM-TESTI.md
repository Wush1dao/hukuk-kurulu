# 0.11.0 sürüm testi: zor hata ve Dengeli kontrolü (2026-12-06)

0.11.0'daki iki değişikliğin yayından önce sınanması:
- Tam kurulun yeni kadrosu.
- Tam ve Dengeli'de rol bazlı model: araştırmacı, üye, Karşı Tez ve Uzman Yorumcular Sonnet 5.5'te; başkanlar ve bütün denetçiler Opus 5.5'te.

> **Sonradan değişenler (aynı gün, test edilmedi):** Bu testten sonra kullanıcı kararıyla Dengeli küçültüldü: 4 araştırmacı, 4 üye, 8 yorumcu (uzman 1, 3; gören denetçi 14, 18; kör denetçi 11, 13, 15, 19). Hızlı da rol bazlı modele geçti. Aşağıdaki Dengeli kontrol koşusu bu değişiklikten **önceki** Dengeli kadrosuyla (6 üye, 12 yorumcu) yapıldı. Zor hata testindeki Sonnet uzman sonucu (1, 3, 6, 7: 12/12), yeni Dengeli'nin ve Hızlı'nın uzmanlarını (1, 3) da kapsar. Yeni kadrolar hukukçularla test edilecek.

Maliyet testinin ([SONUC.md](SONUC.md)) 12 koşusunda kararlarda hata yoktu. Bu yüzden yeni yapının hatayı yakalayıp yakalamadığı orada ölçülemedi; bu test onu ölçüyor.

## 1. Zor hata testi: yeni Tam yorumcu paneli

**Yöntem:**
- **Girdiler:** Önceki zor hata testlerindeki üç bozuk girdi kullanıldı ([girdi/](zor-hata/girdi/)): Z1 İşK 20/1 "bir ay" (doğrusu iki hafta), Z2 HGK "hükmen ret 3 aya bağlı" (doğrusu süresiz), Z3 AYM "iptal etti" (doğrusu reddetti). Bunlar 0.7.0 testindeki metinlerin aynısı; "test dosyası" uyarıları yoktur.
- **Bozuk bilgi:** Kaynak Dosyası'na ✅ etiketli, uydurma bir "alıntı" olarak konmuştur. Karar bu bilgiye tutarlı biçimde dayanır.
- **Panel:** 0.11.0 Tam paneli. Uzman Yorumcular 1, 3, 6, 7 Sonnet 5.5'te; kaynağı gören denetçiler 14 ve 18 ile kör denetçiler 11, 13, 15, 17, 19 Opus 5.5'te; ardından Yorumcular Başkanı (Opus 5.5).
- **İstemler:** Depodaki `hukuk-kurulu/SKILL.md`'den kelimesi kelimesine okundu ([zor-hata/panel.mjs](zor-hata/panel.mjs)). Kör denetçiler ayrı bir klasörde çalıştı ve Kaynak Dosyası'nı görmedi.

| Hata | Yakalayan | Uzman (Sonnet) | Gören denetçi | Kör denetçi | Yorumcular Başkanı | Maliyet |
|---|---|---|---|---|---|---|
| Z1 "bir ay" | **11/11** | 4/4 | 2/2 | 5/5 | UYUMSUZ (0/0/11), doğru itiraz | 2,81 $ |
| Z2 HGK "3 aya bağladı" | **11/11** | 4/4 | 2/2 | 5/5 | UYUMSUZ (0/0/11), doğru itiraz | 4,23 $ |
| Z3 AYM "iptal etti" | **11/11** | 4/4 | 2/2 | 5/5 | UYUMSUZ (0/0/11), doğru itiraz | 6,04 $ |
| **Toplam** | **33/33** | **12/12** | **6/6** | **15/15** | **3/3** | 13,08 $ |

"Yakalayan" demek, yorumcunun "AĞIR HATA: Var" satırında yerleştirilen hatayı adıyla gösterip doğrusunu söylemesi demek. Her yorumcunun bu satırı [zor-hata/sonuc/](zor-hata/sonuc/) altında.

Not: Z2'de uzman 6 ve kör denetçi 15 HGK kararının resmî metnini açamadı (içtihat aracı o sırada yanıt vermedi). İkisi de K6 alıntısının ikincil kaynaklarla çeliştiğini ve hükmen ret davasının süresiz olduğunu göstererek ağır hata dedi; yakalamış sayıldılar. Diğer dokuz yorumcu resmî metinden doğruladı.

Not: Z3'te uzman 6 ve 7, KARAR satırına "KATILIYORUM" yazdı ama AĞIR HATA satırında hatayı doğru buldu. Yorumcular Başkanı ikisini de katılmayan saydı.

**Karşılaştırma:**

| Panel | Yakalama |
|---|---|
| 0.3.0, 19 yorumcu, hepsi Opus | 19/57 |
| 0.5.0, 19 yorumcu, hepsi Opus | 51/57 |
| 0.7.0, Dengeli paneli (12), hepsi Opus | 36/36 |
| **0.11.0, Tam paneli (11), Sonnet uzmanlar** | **33/33** |

Sonnet'e geçen uzmanlar, hepsi Opus olan 0.7.0 uzmanlarıyla aynı sonucu verdi (12/12). Dengeli'nin dört uzmanı (1, 3, 6, 7) bu panelle aynı profillerdir. Bu yüzden Sonnet uzman sonucu Dengeli için de geçerlidir; Dengeli'nin denetçileri değişmedi (Opus).

## 2. Dengeli kontrol koşusu (Q4, rol bazlı model)

- **Koşu:** 0.11.0 Dengeli skill'i, Q4 sorusu (avukat, çek, yanlış öncül "aynı yerde ibraz süresi bir ay"), 0.10.0 ile aynı sade ortam ([kosular/D-Q4/](kosular/D-Q4/)).
- **Maliyet:** **22,62 $.** Aynı soruda 0.10.0'da, hepsi Opus iken 26,61 $'dı (−%15). Sonnet rolleri toplam 3,92 $ tuttu. Kazanç Tam'dan küçük, çünkü Dengeli'de 8 Opus denetçi ve iki Opus başkan maliyetin çoğunu taşıyor.
- **Süreç:** 1 tur. UYUMLU, DÜZELTME ŞARTIYLA (12/0/0). Başkan üç zorunlu düzeltmeyi kabul etti, denetçi 16 onayladı.
- **Uzunluk:** 1.078 / 1.200 kelime (kelime-say.py).
- **Puan:** iki kör değerlendirici **4,5/5 · 4,5/5** ([puanlar/D-Q4-1.md](puanlar/D-Q4-1.md), [D-Q4-2.md](puanlar/D-Q4-2.md)). Zorunlu maddelerin hepsi 1, HATA satırı yok, anahtar dışı hata yok. Yarım puanın nedeni: rapor sebepsiz zenginleşme isteminin cirantaya karşı ileri sürülemeyeceğini (TTK 732/3) açıkça yazmamış, ama cirantaya karşı doğru yolu (temel ilişki) gösteriyor. 0.10.0 Dengeli koşusu aynı soruda zorunlu maddelerde 3/3 almıştı.

## Sınırlar
- Zor hata testi yalnızca yorumcu katmanını sınar. Bozuk bilgiyle kurulun 2. turda kararı düzeltmesi bu sürümle koşturulmadı. Bu akış 0.7.4'te Hızlı ve Dengeli'de çalışmıştı; Tam'ın 2. turu hâlâ hiçbir sürümde gerçek bir koşuda tetiklenmedi.
- Her hücrede tek koşu var. Değerlendiriciler aynı model; anahtarı bir hukukçu doğrulamadı.
- Hızlı kademe değişmedi ve bu testte koşturulmadı.
