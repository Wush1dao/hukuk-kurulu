# Koşu kaydı · Hukuk Kurulu Dengeli 0.11.0 · D-Q4 (çek, geç ibraz, cirantaya başvuru)

- **Başlangıç saati:** Alınamadı. Ana oturumda kabuk aracı yok; saati almak için açılan yardımcı ajan da komutu çalıştıramadı. Sistem tarihi 2026-12-06; senaryo tarihi 2026-12-01.
- **Bitiş saati:** Alınamadı (aynı neden).
- **Ölçülebilen süre:** Alt ajanların bildirdiği süreler toplanırsa en uzun zincir yaklaşık şöyle: araştırma ≈2,5 dk, ilk görüşler ≈0,6 dk, tartışma ≈1,1 dk, Karşı Tez ≈0,7 dk, Başkan ≈5,5 dk, yorumcular ≈1,6 dk, Yorumcular Başkanı ≈2,1 dk, düzeltme ≈2,7 dk, kontrol ≈0,5 dk. Bu yalnızca ajan çalışma süresidir, duvar saati değildir.
- **Maliyet (oturum sayacı):** Rapor yazıldığı sırada yaklaşık 22,1 $ (bütün alt ajanlar dahil).
- **Tur sayısı:** 1 (artı tur sayılmayan bir düzeltme adımı).

## Turlar
| Tur | Son Yorum | Sayılar (Katılıyorum / Kısmen / Katılmıyorum) | Uzman / Denetçi |
|---|---|---|---|
| 1 | UYUMLU, DÜZELTME ŞARTIYLA | 12 / 0 / 0 | Uzman 4/0/0 · Denetçi 8/0/0 (kör 4/0/0) |
| 1 · düzeltme | 3 zorunlu düzeltme Kurul Başkanı'nca kabul edildi; Denetçi 16 ONAYLADI | — | — |

## Alt ajan sayısı
- Yeni başlatılan alt ajan: **28**
  - 1 yardımcı (saat almak için; başarısız)
  - 6 araştırmacı (Masa A ve B × 3)
  - 6 kurul üyesi
  - 1 Karşı Tez Raportörü
  - 1 Kurul Başkanı
  - 12 yorumcu (4 uzman, 4 denetçi, 4 kör)
  - 1 Yorumcular Başkanı
- Aynı ajana devam ettirilen çağrı (SendMessage): **8**. 6'sı kurul içi tartışma, 1'i Başkan'ın düzeltmesi, 1'i Denetçi 16'nın düzeltme kontrolü.
- **Toplam ajan çağrısı: 36** (skill tahmini: ilk tur ≈33 + düzeltme adımı 2 + yardımcı 1).
- Model: Sonnet 24 çağrı (yeni ajan 18: yardımcı 1, araştırma 6, üye 6, Karşı Tez 1, uzman 4; artı 6 tartışma devamı). Opus 12 çağrı (yeni ajan 10: Başkan 1, denetçi 4, kör denetçi 4, Yorumcular Başkanı 1; artı 2 devam: Başkan düzeltmesi, Denetçi 16 kontrolü).

## Sonuç (özet)
Kullanıcının öncülü yanlış bulundu: aynı yerde ödenecek çekte ibraz süresi 10 gündür (TTK 796/1). 25 Mart ibrazı geçtir, bu yüzden (C)'ye karşı kambiyo takibi yapılamaz (HGK E.2018/43 K.2022/300; 12. HD E.2015/33523 K.2016/5249). TTK 814/1'deki 3 yıllık zamanaşımı bu olayda pratik değer taşımaz. Tavsiye edilen yol: temerrüt ihtarı, satış bedeline dayalı genel haciz yoluyla ilamsız takip (koşullu ihtiyati haciz), itirazda arabuluculuk ve itirazın iptali.

## Skill'den sapmalar
1. Kabuk aracı yoktu. Saat kaydı ve `kelime-say.py` çalıştırılamadı; rapor elle sayıldı (1.079 / 1.200). İlk taslak 1.311 kelimeydi ve kısaltıldı.
2. Saat için açılan yardımcı ajan skill'de tanımlı bir rol değildir (Sonnet, başarısız).
3. Geçici klasör ve kör indirme klasörü kullanıcı talimatıyla çalışma klasörünün içinde (skill kör klasörü çalışma klasörünün dışında ister).
4. Onay ve kritik olgu soruları kullanıcı talimatıyla atlandı; bilinmeyenler VARSAYIMLAR'a yazıldı.
5. Tartışma turunda ve Karşı Tez'de "arama yapma / en fazla 3 arama" sınırlarına uyulduğu ajan dökümleri okunmadan doğrulanamadı (araç çağrısı sayıları yüksek: 11-16).
6. Bedesten içtihat aracı araştırma aşamasında erişim sınırı verdi.
7. Raporda TTK, TBK, İİK, KEP ve HMK kısaltmaları avukat profili nedeniyle açılmadı.

## Dosyalar
- Rapor: hukuk-kurulu-raporu-2026-12-01-cek-ciranta-ibraz.md
- Süreç Dosyası: hukuk-kurulu-raporu-2026-12-01-cek-ciranta-ibraz-surec.md
- Ara dosyalar: gecici/ (kaynak dosyası, görüşler, kararlar, yorumlar), kor-indirme/ (kör girdi ve kör yorumlar)
