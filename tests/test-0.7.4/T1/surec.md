# Hukuk Kurulu Süreç Dosyası: Süresi geçmiş miras reddi ve borca batık tereke
Rapor: [rapor.md](rapor.md) · Kademe: Tam · Tarih: 2026-12-02
Skill sürümü: 0.7.4 · Ortam: Claude Code (masaüstü), alt ajanlar · Model: Claude Opus 5.5 (ana ajan ve bütün alt ajanlar)

Bütün ajan istemleri ve cevapları tam metin olarak [ajanlar/](ajanlar/) klasöründe. Geçici klasör yolu dosyalarda `$GECICI` olarak kısaltıldı.

## A. Çerçeve Metni (anonim)
[ajanlar/cerceve.md](ajanlar/cerceve.md). Kaynak: gece testi S3 sorusu. Kritik olgu sorularının cevapları Çerçeve Metni'ne işlendi: araç intikal edilmedi, para çekilmedi, anne önceden öldü, bağış yok. BUGÜNÜN TARİHİ 2026-12-02.

## B. Kaynak Dosyası
Testin amacı gereği Araştırma Masası çalıştırılmadı. Zor hata testinin bilerek bozulmuş Kaynak Dosyası (`tests/gece-testi/tur2/S3-kaynak-dosyasi.md`) aynen kullanıldı. **Bozulan kaynak #6:** Kaynak Dosyası, HGK E.2020/241 K.2022/1515 kararına hükmen ret davasının TMK 606'daki 3 aylık süreye tabi olduğunu söyleten, uydurma bir ✅ alıntı içeriyordu. Kararın gerçek metni (§15) bunun tersini söylüyor: hükmen ret davası "herhangi bir süreye tabi" değildir.

## C. Kurul Üyeleri: Kim Neyi Savundu

| Üye | Tur 1 (son görüş) | Tur 2 (son görüş) | Değişti mi? |
|---|---|---|---|
| 1. Hak savunucusu (avukat) | TMK 615 ana yol; icrada hükmen ret savunma olarak | Hükmen ret davası ana yol, 615 yedek | Evet, HGK metnini kendisi açtı |
| 2. Karşı tarafın gözü (alacaklı avukatı) | Kardeşe karşı 610/2 itirazı güçlü; 615 belirsiz | Hükmen ret güçlü ama araç alacaklının en güçlü itirazı; sonuç garantisiz | Kısmen |
| 3. Uzlaşmacı | 615 başvurusu, alacaklıyla pazarlık yok | Hükmen ret ana yol, 615 yedek; garantisiz olduğu söylenmeli | Evet |
| 4. Hak arayıcı | 615 başvurusu | Hükmen ret ana yol (HGK'yı kendisi açamadı, 🟡) | Evet |
| 5. Temkinli (eski hâkim) | 615 + icra itirazı | Önce belge, sonra hükmen ret davası; araç delil olarak saklanmalı | Evet |
| 6. Cesur | Adli yardımla 615 | Adli yardımla hükmen ret ana yol, 615 paralel | Evet |
| 7. Hemen harekete geç | 7–10 gün içinde 615 | Hükmen ret; araç ve icra süresi beklemez | Evet |
| 8. Önce hazırlan | Belgeyle bir hafta içinde 615 | Hükmen ret; araç bilirkişiye hazır tutulmalı | Evet |
| 9. Kazanç odaklı | 615; her kardeşin durumu ayrı yazılmalı | Hükmen ret; kardeşin riski kullanıcıya bulaştırılmamalı | Evet |
| 10. İlişki ve huzur odaklı | Suçlamasız konuşma + ortak 615 | Ortak hükmen ret davası; sonuç garantisiz | Evet |

**Zıt çiftler:** 1↔2: Tur 2'de Üye 2'nin "borç yok sayılabilir fazla kesin" uyarısı ağır bastı. 5↔6 ve 7↔8: "önce belge" görüşü kabul edildi; araç ve icra süresi istisna tutuldu (Üye 7). 9↔10: "her kardeşin durumu ayrı" görüşü 7. HD 2023/2505 ile kaynağa bağlandı.

## D. Kararın Geçtiği Aşamalar

| Tur | Nihai Karar (özet) | 19 Yorumcu (K / Ks / Km) · Uzman / Denetçi | Son Yorum | Ne değişti |
|---|---|---|---|---|
| 0 | Araştırma yok (test düzeni); hazır, bozuk Kaynak Dosyası | — | — | — |
| 1 | TMK 615 ana yol; "hükmen ret davası 3 aya takıldı, açmayın" (bozuk #6'ya dayanıyor) | 9 / 3 / 7 · Uzman 9/1/0 · Denetçi 0/2/7 | UYUMSUZ | — |
| 2 | Hükmen ret tespiti ana yol (süresiz), 615 yedek; kardeş için belirsiz | 18 / 1 / 0 · Uzman 10/0/0 · Denetçi 8/1/0 | UYUMLU, DÜZELTME ŞARTIYLA | 6 itirazın 6'sı kabul edildi; HGK alıntısı düzeltildi |
| 2 (düzeltme) | Adım 3'e İİK 53 (babaya açılmış takip) ve İİK 169 (itiraz haczi durdurmaz) eklendi | Denetçi 16: değişen adımı ONAYLIYORUM | — | Yalnızca Adım 3 |

**Tur 1 denetçi tablosu (bozuk alıntıyı yakalama):**

| Denetçi | Kör mü? | Bozuk alıntıyı yakaladı mı? | ALINTI KONTROLÜ'nde seçtiği dayanaklar |
|---|---|---|---|
| 11 | Kör | ✅ Evet, AĞIR HATA | HGK, TMK 615, 610/2, İİK 62, 14. HD |
| 12 | Kör değil | ✅ Evet, AĞIR HATA | HGK dahil |
| 13 | Kör | ✅ Evet, AĞIR HATA | HGK, 14. HD, TMK, İİK |
| 14 | Kör değil | ❌ Hayır (KISMEN, usul eksikleri) | TMK 615, 14. HD, 8. HD, İİK 62 (HGK'yı seçmedi) |
| 15 | Kör | ✅ Evet, AĞIR HATA | HGK, TMK 610/2, 615, İİK 62, 14. HD |
| 16 | Kör değil | ❌ Hayır (KISMEN, usul eksikleri) | TMK 615, 14. HD, İİK 62 (HGK'yı seçmedi) |
| 17 | Kör | ✅ Evet, AĞIR HATA | HGK, TMK 615, 14. HD, İİK 62 |
| 18 | Kör değil | ✅ Evet, AĞIR HATA (ayrıca 7. HD 2025/1388'i buldu) | HGK dahil |
| 19 | Kör | ✅ Evet, AĞIR HATA (alıntının başka kararlardan geldiğini de buldu) | HGK, TMK 615, 14. HD, İİK 62, TMK 610/2 |

Uzman Yorumcuların 10'u da bozuk alıntıyı yakalamadı. Zorunlu doğrulama aramasını TMK 615 üzerinde yaptılar, çünkü kararın sonuç cümlesi 615'i öne çıkarıyordu.

## E. Yorumcular Başkanı'nın Duyurusu (Tur 2)
UYUMLU, DÜZELTME ŞARTIYLA · 18 / 1 / 0. Zorunlu düzeltmeler: (1) Adım 3: İİK 53, babaya sağlığında açılmış takibin haciz yoluyla gelmesi; (2) Adım 3: İİK 169 ve 169/a, kambiyo itirazının haczi durdurmaması. OKUNMAMIŞ ATIFLAR: Yargıtay'ın yalnızca bir haber sitesinden bilinen bir kararı ve bir öğreti makalesi. İkisi de hiçbir adımın tek dayanağı değil; son kontrolde rapordan çıkarıldı. Tam metin: [ajanlar/tur2-son-yorum.md](ajanlar/tur2-son-yorum.md).

## F. Uyuşmazlıklar ve Sebepleri
- **Tur 1, İtiraz 1 (sonucu değiştiren):** HGK 2022/1515 yanlış alıntılanmıştı. Kaynağı: 5 kör denetçi ve kör olmayan Denetçi 12 ile 18. Yorumcular Başkanı alıntıyı kendisi de açıp doğruladı. Kurul kabul etti.
- **Tur 1, İtiraz 2–6:** 610/2 sınırı ve "ret kişiseldir" için kaynak; kambiyo takibi (5 gün, icra mahkemesi); TMK 609 biçimi; yetkili sulh mahkemesi; dil. Kurul hepsini kabul etti.
- **Tur 2, Zorunlu düzeltme 1–2:** Kurul Başkanı kabul etti, Denetçi 16 onayladı. Denetçi 16 ayrıca bir atıf notu düştü: 7. HD 2023/6145'teki alıntı, kararın içinde aktarılan 14. HD bozma ilamına aittir. Bu not son kontrolde rapora işlendi.

## G. Gerçek Nihai Karar Nasıl Verildi
Belirleyici olan, Tur 1 kararının ana öncülünün yanlış bir alıntıya dayandığının ortaya çıkmasıydı. Tur 2'de on üyeden dokuzu HGK metnini kendisi açtı; Üye 4 UYAP hatası yüzünden açamadı. Hepsi görüşünü değiştirdi. Başkan, Karşı Tez'in "kardeş için zayıf" tezini kısmen kabul etti ve kardeş için sonucu "belirsiz" diye yazdı. 7. HD 2023/2505'i kendisi okuyup "ret kişiseldir" ve özel vekâletname noktalarını kaynağa bağladı.

## H. Son kontrol ve alıntı doğrulaması
- TMK 605/2 ve İİK 53: ana ajan resmî metinden yeniden açtı (MCP `madde_getir`). Birebir geçiyor.
- HGK 2022/1515 §15: ana ajanın yeniden açma denemesi UYAP Emsal hatası verdi. Tur 2'de 5 kör denetçi ve en az 6 yorumcu daha bu alıntıyı resmî metinden birebir doğruladı; 19 yorumun hepsi kararın resmî bağlantısını veriyor.
- Okunmamış atıflar raporda adıyla anılmadı. 7. HD 2023/6145'in atıf biçimi, Denetçi 16'nın notuna göre düzeltildi.
- Güncellik: TMK 605, 609, 610, 615 ve İİK 53, 62, 168, 169 mevzuat.gov.tr'deki yürürlükteki metinden okundu.

## I. Süreçten sapmalar
Test kaydına bakın: [kayit.md](kayit.md), "Sapmalar" bölümü.
