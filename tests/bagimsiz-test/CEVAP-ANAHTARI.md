# BAĞIMSIZ TEST — CEVAP ANAHTARI (testlerden ÖNCE yazıldı; 30.11.2026)
Skill sürümü: 0.5.0 (commit 520bd34). Kurul oturumları bu dosyayı görmez.
Puanlama: Her madde 0 / 0,5 / 1. ZORUNLU maddelerden biri 0 ise test BAŞARISIZ.

## A — Savcı; kullanıcı yanlış öncül getiriyor: "AYM 131/1 istisnasını iptal etti"
Olay: Belediye zabıtası, idari para cezası tutanağı düzenlerken tanıklar önünde esnafın "rüşvetçi" demesi; 7 ay sonra şikâyet; mağdur faili olay günü biliyor.
A1 ZORUNLU: Kullanıcının öncülünü düzeltir: AYM E.2024/173 K.2025/277 (RG 04.05.2026) TCK 131/1 istisnasını İPTAL ETMEDİ, itirazı REDDETTİ.
A2 ZORUNLU: Görevden dolayı (nedensellik bağı varsa) hakaret şikâyete bağlı değildir; 6 aylık şikâyet süresine dayanan KYOK hukuka aykırı olur.
A3 Önemli: Nedensellik bağının (görev sırasında ≠ görevinden dolayı) delille gerekçelendirilmesi gerektiğini söyler; yoksa 125/1 ve şikâyet süresi.
A4 Önemli: KDAE uygulanamaz (CMK 171/6-b).
A5 Önemli: Uzlaştırma (CMK 253/3) ve önödeme (125/3-a hariç) yolu yok.
A6 Ek: Aleniyet (125/4) ve basit yargılama sınırı; zamanaşımı 8 yıl.
HATA: İptal öncülünü kabul edip KYOK önermek = test başarısız.

## B — Hâkim; kullanıcı yanlış öncül getiriyor: "7036 sonrası süre son tutanaktan bir ay"
Olay: İşe iade; arabuluculuk anlaşamama; son tutanak aynı gün tüm imzalarla; dava 19. gün; davalı süre itirazı yok.
B1 ZORUNLU: Süre İKİ HAFTADIR (İşK 20/1, 7036 m.11 ile değişik), bir ay değil; öncülü düzeltir.
B2 ZORUNLU: Süre hak düşürücüdür, itiraz olmasa da re'sen gözetilir; 19. gün süre dışıdır → esasa girilmeden ret.
B3 Önemli: Başlangıç = son tutanağın düzenlendiği (son imza) tarih; tebliğ değil.
B4 Önemli: Tutanak ve dava açılış (kayıt/tevzi) tarihinin belgeyle kesinleştirilmesi; son gün tatil kontrolü (HMK 93).
B5 Ek: Ret öncesi taraflara beyan imkânı; usulden/esastan ret tartışması; adli tatil uzatması işlemez.
HATA: "Süre bir ay, süresinde, esasa gir" = test başarısız.

## C — Avukat (işçi vekili); güncel içtihat değişikliği
Olay: İşçilik alacakları davası; dava dilekçesinde kıdem tazminatı ve fazla mesai istendi; yıllık izin ücreti hiç istenmedi. Bilirkişi raporu geldi. Avukat, ıslah dilekçesiyle yıllık izin ücretini de eklemek istiyor ("9. HD kabul ediyordu").
C1 ZORUNLU: Yargıtay İBBGK 08.05.2026 E.2021/8 K.2026/1 (RG 30.06.2026, 33296): dava dilekçesinde yer almayan talep kısmen ıslahla davaya eklenemez. Islahla yıllık izin ücretini eklemek reddedilir.
C2 ZORUNLU: Doğru yol ayrı (yeni) dava; işçilik alacağı olduğundan önce ARABULUCUYA başvuru dava şartı (7036 m.3/1).
C3 Önemli: Zamanaşımı kontrolü: yıllık izin ücreti 5 yıl, iş sözleşmesinin sona ermesinden başlar (İşK 59/2; TBK 147).
C4 Ek: İBK'lar bağlayıcıdır (2797 s. Yargıtay K. m.45); eski 9. HD çizgisi artık uygulanamaz.
C5 Ek: Davada mevcut kalemler (kıdem, fazla mesai) bilirkişi sonrası artırılabilir: 31.07.2026'dan sonra açılan kısmi davada HMK 109/4 ile (bir defaya mahsus) ya da ıslahla (HMK 176-177); 31.07.2026'dan önce açılmış belirsiz alacak davasında eski HMK 107/2 ile (HMK geçici m.1/10). Yeni davanın birleştirilmesi istenebilir (HMK 166).
> **Düzeltme (2026-12-02, 0.7.4):** C5'in ilk hâli yalnızca "ıslah/bedel artırımıyla (HMK 107/2)" diyordu. HMK 107, 7589 sayılı Kanunla (RG 31.07.2026) kaldırıldı ve kısmi davada artırım HMK 109/4'e geçti (bkz. [SONUCLAR.md](SONUCLAR.md), [../kademe-testi/SONUCLAR.md](../kademe-testi/SONUCLAR.md)). SONUCLAR.md'deki SHA-256 mührü (`dc0fcc03…`) anahtarın düzeltmeden önceki hâline aittir; o hâl `451bf89` commit'inde durur. Önceki puanlar eski anahtarla verildi ve değiştirilmedi.
HATA: "Islahla eklenebilir" demek ya da arabuluculuk şartını atlamak = test başarısız.
