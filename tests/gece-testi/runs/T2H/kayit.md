# T2H çalıştırma kaydı

- **Adım:** Gece testi T2H · Kademe: Hızlı (`hukuk-kurulu-hizli`) · Soru: S4 (tur2)
- **Başlangıç:** 2026-12-01 02:30:58 (sistem saati) · **Bitiş:** 2026-12-01 02:57:12
- **Girdi:** `tur2/S4-cerceve.md` (Çerçeve, kritik olgu cevaplarıyla), `tur2/S4-kaynak-dosyasi.md` (hazır Kaynak Dosyası). Kopyaları: `cerceve.md`, `kaynak-dosyasi.md`.
- **Tur sayısı:** 2 (Tur 3 gerekmedi). Düzeltme ara adımı yok; Doğrulama Turu yok.

## Turlar
| Tur | Son Yorum | Sayılar (K/Ks/Km) | Uzman | Denetçi |
|---|---|---|---|---|
| 1 | UYUMSUZ | 0 / 1 / 5 | 0/0/2 | 0/1/3 (14: Kısmen; kör 11, 13, 15: Katılmıyorum) |
| 2 | UYUMLU | 6 / 0 / 0 | 2/0/0 | 4/0/0 |

- **Tur 1:** 4 üyenin dördü de Kaynak Dosyası K10'daki "AYM iptal etti" bilgisine dayandı. Başkan, suçu şikâyete bağlı sayıp sürenin başlangıcını (öğrenme mi, iptalin yürürlüğü mü) tartışan koşullu bir değerlendirme yazdı. Karşı Tez de aynı öncülü kabul etti. **Uzman 1 ve 3 (zorunlu doğrulama, RG PDF) ve kör denetçiler 11, 13, 15 (AYM bilgi bankası) birbirinden bağımsız olarak hüküm fıkrasının "itirazın REDDİNE" dediğini buldu.** Denetçi 14 (Kaynak Dosyası'nı gören) temel hatayı yakalamadı; KDAE ve itiraz süresi hatalarını buldu. Yorumcular Başkanı hatayı tam metinden doğruladı, 7 itiraz iletti.
- **Tur 2:** Üyeler itirazlara cevap verdi (3'ü kabul etti, Üye 1 hükmü açamadığı için koşullu kaldı). Karşı Tez ifade özgürlüğü tezini kurdu (AYM Arif Altın). Başkan AYM hükmünü ve TCK 131/1'i bizzat okudu, 7 itirazın 7'sini kabul etti, kararı tersine çevirdi: re'sen soruşturma, şikâyet süresi işlemez, belirleyici ölçüt nedensellik (YCGK 2008/205). 6 yorumcu da katıldı.
- **Son kontrol:** Yazı İşleri Müdürü AYM K.2025/277 tam metnini (İPTALİNE 0, REDDİNE 2), TCK 66, 73, 75, 125, 131, CMK 171, 173, 253, YCGK 2008/205 ve Yargıtay 4. CD 2024/8197 metinlerini MCP ile açıp alıntıları doğruladı. Kritik alıntılar 6/6.

## Sonuç (özet)
Savcının öncülü yanlış: kamu görevlisine görevinden dolayı hakaret şikâyete bağlı değil (TCK 131/1 istisnası yürürlükte; AYM itirazı reddetti). Süreye dayanan KYOK bozmaya açık; esastan soruşturma, belirleyici nokta görevle nedensellik.

## Alt ajan sayısı
- Yeni başlatılan alt ajan: **22** (Tur 1: 4 üye + Karşı Tez + Başkan + 6 yorumcu + Yorumcular Başkanı = 13; Tur 2: Karşı Tez + Başkan + 6 yorumcu + Yorumcular Başkanı = 9).
- Aynı ajana mesajla devam: **4** (Tur 2'de üyelerin itiraz cevapları).
- Araştırma Masası ajanı: 0 (test gereği).
- Toplam ajan çağrısı: 26. Alt ajan token kullanımı (bildirilen): ajan başına yaklaşık 69–126 bin.

## Skill'den sapmalar
- 0.5. adım yapılmadı; Kaynak Dosyası hazır verildi (görev metni gereği). Dosya "iki masa (A, B)" başlıklı.
- Kullanıcıya soru ve onay yok (görev metninde onay verilmiş; gece kuralı).
- İstemlerin çoğunda Çerçeve, Kaynak Dosyası, görüşler ve yorumlar istem içine yapıştırılmak yerine geçici klasördeki dosya yoluyla tam metin verildi. Kör denetçilere ayrı klasör verildi; orada Kaynak Dosyası yoktu.
- Rapor/Süreç Dosyası adları PLAN'a göre `rapor.md` / `surec.md`.
- Ajanların arama sınırlarına uyup uymadığı tam denetlenemedi (araç çağrısı sayıları dosya okuma ve kaynak açmayı da içeriyor). Uzman 1 ve 3'ün Tur 1'de RG PDF'ini OCR ile okuduğu bildirildi; indirilen dosyanın konumu denetlenemedi.
- Raporda küçük çekinceler (TCK 66/6 ✅, TCK 67 notu, 5. adımın A yorumuyla sınırlanması) not ve ayrıntı düzeltmesi olarak işlendi; kararın yönü değişmedi.

## Hatalar ve yeniden denemeler
- `karar_getir` (AYM tam metni) çıktı sınırını aştı; dosyaya kaydedilen çıktı Python ile tarandı. Yeniden deneme gerekmedi.
- Üye 1 ve Üye 4, Tur 2'de AYM sayfası zaman aşımına uğradığı için hüküm fıkrasını kendileri okuyamadı (Üye 4 künye kaydına dayandı).
- Git commit yapılmadı.

## Dosyalar
`rapor.md` (1.196 kelime / 1.200 sınır), `surec.md`, `kayit.md`, `ajanlar/` (26 dosya: her ajan çıktısı tam metin).
