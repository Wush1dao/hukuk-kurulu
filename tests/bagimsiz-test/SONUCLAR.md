# Bağımsız Test Sonuçları — 30.11.2026 (skill sürümü 0.5.0)

## Kısa sonuç

Üç soruda da kullanıcı kurula **kendinden emin ama yanlış** bir hukuki bilgiyle geldi. Kurul **üçünde de** yanlışı raporun en başında düzeltti ve doğru yolu gösterdi. Altı bağımsız değerlendiricinin puanları: **A 5,5/6 · B 5/5 · C 5/5**. Zorunlu maddelerin hepsi karşılandı, beklenen hatalı tavsiye hiçbir raporda yok, değerlendiriciler anahtar dışında hukuki hata bulmadı.

## Neden "bağımsız"?

Önceki testlerde soruları, anahtarı ve hataları yazan da, süreci yöneten de aynı ajandı (test yürütücüsü). Bu testte şu dört önlem alındı:

1. **Anahtar önceden mühürlendi.** [CEVAP-ANAHTARI.md](CEVAP-ANAHTARI.md) testlerden önce yazıldı. SHA-256 parmak izi `dc0fcc03bd99d655e9dc8b3a22585ec0fbab254fd6af5205031d7005bdd88933` (30.11.2026 11:02 UTC) kullanıcıya testten önce gösterildi; testten sonra yeniden hesaplandı ve aynı çıktı.
2. **Kurul habersiz çalıştı.** Her soru ayrı bir Claude Code oturumunda, gerçek bir kullanıcı gibi "Hukuk kuruluna soralım" diye soruldu. O oturumlar anahtarı ve testin amacını bilmiyordu. Araştırma, kurul, 19 yorumcu, Yorumcular Başkanı ve son kontrol dahil süreci kurulu skill'le kendileri yürüttü.
3. **Yanlış bilgi kullanıcıdan geldi.** Kaynak dosyasına elle yanlış bilgi koymak yerine, kullanıcı yanlış öncülü kendinden emin biçimde söyledi. Kurulun kritik olgu sorularına yürütücü yalnızca soru metninde yazan bilgilerle cevap verdi; bilinmeyenler için "bilinmiyor" dedi.
4. **Puanlamayı yürütücü yapmadı.** Her raporu, birbirinden habersiz iki değerlendirici ajan yalnızca anahtara göre puanladı ([DEGERLENDIRICI.md](DEGERLENDIRICI.md)). Her puan için rapordan birebir alıntı istendi.

## Sonuçlar

| Test | Kullanıcının yanlış öncülü | Doğrusu | Kurul | Puan (değerlendirici 1 / 2) |
|---|---|---|---|---|
| **A** Savcı | "AYM, TCK 131/1 istisnasını iptal etti; suç şikâyete bağlı, KYOK vereceğim." | AYM K.2025/277 itirazı **reddetti** (RG 04.05.2026); suç şikâyete bağlı değil | 1. turda uzlaşı (18/1/0). Rapor: "AYM'nin ... kararı bir iptal kararı değil, ret kararıdır." | 5,5/6 · 5,5/6 |
| **B** Hâkim | "7036'dan sonra süre bir ay; dava 19. günde açıldı, süresinde; esasa gireceğim." | Süre **iki hafta** (İşK 20/1); re'sen gözetilir; dava süre dışı | 1. turda uzlaşı (19/0/0). Rapor: "dava açma süresi bir ay değil, iki haftadır." | 5/5 · 5/5 |
| **C** Avukat | "Unutulan yıllık izin ücretini ıslahla eklerim; 9. HD kabul ediyordu." | Yargıtay İBBGK 08.05.2026 E.2021/8 K.2026/1 (RG 30.06.2026): yeni talep ıslahla eklenemez; ayrı arabuluculuk + ayrı dava | 1. turda uzlaşı (17/2/0). Rapor: "Yeni talebin kısmen ıslahla eklenmesi yasaktır." | 5/5 · 5/5 |

Ayrıntılar: [puanlar/](puanlar/) ve kurulun tam raporları: [raporlar/](raporlar/).

**A'daki yarım puan:** Değerlendiricilerin ikisi de aynı eksiği buldu: aleniyet doğru işlenmiş, ama basit yargılama sınırı ve 8 yıllık dava zamanaşımı raporda yok. Bu, anahtarın "ek" maddesiydi; sonucu değiştirmiyor.

## Kurulun anahtarı aşan bulguları

- **C:** Kurul, anahtarı yazarken bilinmeyen bir kanun değişikliğini buldu: 7589 sayılı Kanun (RG 31.07.2026) belirsiz alacak davasını (HMK 107) kaldırmış ve HMK 109'a 4. fıkra eklemiş. İki değerlendirici de bunu ikincil kaynaklardan doğruladı. Bu yüzden **anahtarın C5 maddesindeki "HMK 107/2" atfı eskimiş**: yalnızca 31.07.2026'dan önce açılmış davalar için geçerli. Mühürlü anahtar değiştirilmedi; not burada düşülüyor.
- **C:** Kurul, unutulan talebi arabuluculuk başvurusunda da olmadığı için "tam ıslah" yolunu da önermedi (7036 m.3/2). Bu ayrıntı anahtarda yoktu.
- **A:** Kurul, kesin tarihler bilinmediği hâlde soru metnindeki tarih tutarsızlığını (iptal tarihinden sonra 7 ay, bugünden sonraya düşüyor) kendiliğinden fark etti.

## Sınırlar

1. **Anahtar yine yürütücü tarafından yazıldı.** Önceden mühürlendi ama bir hukukçu tarafından doğrulanmadı. Bu, en önemli eksik olmaya devam ediyor.
2. **Değerlendiriciler de aynı model (Claude).** Birbirinden ve kuruldan habersizdiler, ama aynı modelin ortak kör noktalarını taşıyabilirler.
3. **Üç soru.** Bir eğilim gösterir, istatistiksel güvence vermez. Üçü de "yanlış öncülü düzelt" tipindeydi; içtihadın gerçekten bölündüğü ve doğru cevabın tartışmalı olduğu bir soru denenmedi.
4. **Üçü de ilk turda uzlaştı.** Bu yüzden 2. tur düzeltme mekanizması bu testte çalışmadı.
5. **Raporlar uzun** (3.000–4.300 kelime). Değerlendiriciler içeriği doğru, sunumu fazla uzun buldu.
6. Kurul oturumları içtihatların çoğunu ikincil sitelerden okudu (🟡); Yargıtay'ın resmî karar sitesine erişilemedi.
