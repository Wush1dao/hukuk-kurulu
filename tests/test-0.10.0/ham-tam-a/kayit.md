# Koşu kaydı: hukuk-kurulu 0.10.0 (Tam), test "ham-tam"

- **Başlangıç saati:** yaklaşık 21:30 (2026-12-05, yerel saat). Ölçüm notu: ortamda komut çalıştırma aracı yoktu; ilk ScheduleWakeup çağrısı "22:06'da, 1850 sn sonra" dedi, yani o an ≈21:35 idi; skill yükleme ve hazırlık bundan birkaç dakika önce başladı.
- **Bitiş saati:** yaklaşık 22:28 (2026-12-05). Ölçüm notu: son ScheduleWakeup çağrısı "23:27'de, 3547 sn sonra" dedi.
- **Toplam süre:** yaklaşık 58 dakika.
- **Harcama (ortamın bildirdiği USD bütçe sayacı):** rapor yazımı bitiminde ≈46,9 $ / 80 $.

## Turlar

- **Tur sayısı:** 1 (artı tur sayılmayan 1 zorunlu düzeltme adımı). Doğrulama Turu açılmadı.

| Tur | Son Yorum | Sayılar (Katılıyorum / Kısmen / Katılmıyorum) | Uzman | Denetçi |
|---|---|---|---|---|
| 1 | UYUMLU, DÜZELTME ŞARTIYLA (3 zorunlu düzeltme; Kurul Başkanı üçünü kabul etti, Kaynak Denetçisi 18 onayladı, yeni hata yok) | 10 / 9 / 0 | 8 / 2 / 0 | 2 / 7 / 0 |

## Alt ajanlar

- **Başlatılan yeni alt ajan:** 38
  - Araştırma Masası: 6 (A-1..3, B-1..3)
  - Kurul Üyesi: 10
  - Karşı Tez Raportörü: 1
  - Kurul Başkanı: 1
  - Yorumcu: 19 (10 uzman, 4 kaynak denetçisi, 5 kör kaynak denetçisi)
  - Yorumcular Başkanı: 1
- **Var olan ajana devam (SendMessage) çağrıları:** 12 (10 kurul üyesi tartışma turu, Kurul Başkanı düzeltmesi, Kaynak Denetçisi 18 düzeltme kontrolü)
- **Toplam ajan çağrısı:** 50
- Bütün alt ajanlar `general-purpose`, ayrı model seçilmedi (ana oturumun modeli).

## Skill'den sapmalar

1. **Kör denetçiler ayrı mesajlarda başlatıldı:** 14 kör olmayan yorumcu + kör 11 bir arada; kör 13, 15, 17, 19 birkaç dakika sonra (her kör istemine Çerçeve ve Nihai Karar'ın tam metni elle yapıştırıldığı için). Yorumcular birbirini görmedi; yalnızca paralellik bozuldu.
2. **Geçici klasör:** Kullanıcı talimatı gereği `gecici/` ve `kor-indirme/` çalışma klasörünün içinde (skill çalışma klasörü dışını önerir).
3. **Saat ölçümü:** Komut aracı olmadığı için saatler yaklaşık; ScheduleWakeup çıktısından türetildi. Bu amaçla iki ScheduleWakeup çağrısı yapıldı (biri 22:06'da tetiklendi, son kurulan iptal edildi).
4. **0.6. adım:** Kullanıcıya soru sorulmadı (kullanıcı talimatı: cevap verecek kimse yok); bilinmeyenler VARSAYIMLAR'a yazıldı.
5. **Profil uyarlamaları:** Uzman yorumcu 4, 9, 10 ve Kaynak Denetçisi 16 anayasa hukukuna uyarlandı (ayrıntı Süreç Dosyası I.7).
6. **Düzeltme aşamasında Kurul Başkanı'na 2 ek arama** hakkı verildi (skill sayı belirtmiyor).
7. **Öğreti tam metinleri** hiçbir ajan tarafından okunamadı (erişim engelleri); rapor bunu açıkça yazıyor.
8. **.gitignore:** Çalışma klasöründe `.gitignore` yok; depo kökündeki `.gitignore` bu klasörün dışında olduğu için (kullanıcı talimatı) okunmadı. Raporlar git'e eklenmeden önce kontrol edilmeli.

## Çıktılar

- Rapor: `hukuk-kurulu-raporu-2026-12-05-aym-kararlarinin-baglayiciligi.md`
- Süreç Dosyası: `hukuk-kurulu-raporu-2026-12-05-aym-kararlarinin-baglayiciligi-surec.md`
- Ara metinler: `gecici/` (araştırma, üye, tartışma, karşı tez, nihai karar ve düzeltilmiş hâli, yorumlar, Son Yorum, düzeltme kontrolü) ve `kor-indirme/` (kör denetçi cevapları)
