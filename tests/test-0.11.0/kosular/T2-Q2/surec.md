# Hukuk Kurulu Süreç Dosyası: İnternetten alınan süpürge bozuldu, "14 gün geçti" cevabı
Rapor: hukuk-kurulu-raporu-2026-12-01-internet-alisverisi-ayipli-mal.md · Kademe: Tam (test kopyası t2: azaltılmış kadro, rol bazlı model) · Tarih: 2026-12-01 (bilgi tarihi 2026-12-06)
Skill sürümü: 0.10.0-t2 · Ortam: Claude Code (Agent aracı, alt ajanlar) · Model: ana oturum Opus 5.5; rol dağılımı aşağıda

**Model dağılımı:** Araştırmacılar (4), Kurul Üyeleri (5, ilk görüş ve tartışma), Karşı Tez Raportörü (1), Uzman Yorumcular (4): `sonnet`. Kurul Başkanı (karar ve düzeltme), Kaynak Denetçileri (7, kör olanlar ve düzeltme kontrolü dahil), Yorumcular Başkanı: `opus`. Kaynak Dosyası birleştirme, son kontrol ve rapor: ana oturum (Opus). Saat okuma yardımcısı: `haiku` (skill dışı, bkz. I).

Tam metinler geçici klasördedir: `gecici/` (Kaynak Dosyası, görüşler, tartışma, karşı tez, kararlar, kaynağı gören yorumcuların cevapları, Son Yorum, düzeltme kontrolü) ve `kor-indirme/` (kör girdi dosyası ve kör denetçilerin cevapları).

## A. Çerçeve Metni (anonim)

Tam metin: `gecici/cerceve-metni.md`. Özet: Tüketici, 05.10.2026'da internetten kişisel kullanım için 4.000 TL'ye yeni bir süpürge aldı; ürün 08.10.2026'da teslim edildi; cayma hakkı konusunda bilgilendirildi. Kılavuza uygun kullanımda 20.11.2026'da arızalandı, 21.11.2026'da site mesajıyla bildirildi; satıcı "iade süreniz geçti" dedi. Bilinmeyenler (varsayım): satıcının aracı platform olup olmadığı, garanti belgesi/uzun garanti, 21.11 mesajında ne istendiği. Gizlilik Kontrolü: çıkarılacak kişisel bilgi bulunmadı.

## B. Kaynak Dosyası özeti

Tam metin: `gecici/kaynak-dosyasi.md` (4 araştırmacı, 2 masa).
- TKHK (6502) m.10/1, 11/1-2-4-5-6, 12/1-3, 48/4, 48/5-6, 68/1-3-4, 70/1-3, 73, 73/A — ✅ Resmî (mevzuat.gov.tr, `madde_getir`) [A+B]
- Yargıtay 3. HD E.2023/4007 K.2024/3633 (BAM uyuşmazlık giderme; ihbar külfeti yok, 6 ay içinde ispat satıcıda) — ✅ [B]
- Yargıtay 3. HD E.2024/425 K.2025/1083 (bildirim yükümlülüğü aranmaz; TMK m.2 riski) — ✅ [B]
- Yargıtay 3. HD E.2022/4709 K.2023/1274 (ihbar külfeti kaldırıldı) — ✅ [A]
- 2026 hakem heyeti sınırı 186.000 TL (RG 23/12/2025, S.33116 Tebliğ) — 🟡 (Lexpera aynası, hukuk haber sitesi) [A+B]
- Masalar arası farklar: (1) m.48'in iptal edilen fıkrası (A: belirsiz; B: m.48/5) — denetimde çözüldü, bkz. F; (2) parasal sınır 30.000 / 186.000 TL — sonucu değiştirmez; (3) arabuluculuk (A-2 doğrulayamadı; diğerleri m.73/A okudu).
- Tuzaklar: 14 gün yalnızca caymadır; "iade süreniz geçti" cevabı ayıp haklarını kaldırmaz; eski "30 gün ihbar" gerekçeleri; hakem heyeti yerine doğrudan dava; uzun sessizlikte TMK m.2.
- Erişim notu: Masa A-2'de UYAP Emsal araması HTTP 405 verdi.

## C. Kurul Üyeleri: Kim Neyi Savundu

| Üye | Savunduğu görüş | Neden | Süreçte değişti mi? |
|---|---|---|---|
| 1. Hak savunucusu, avukat | 14 gün yalnızca caymadır; dört seçimlik haktan birini isteyin, olmazsa hakem heyeti | TKHK m.11-12, ispat yükü satıcıda | Kısmen: delil saklama ve açık seçimli yazılı talep eklendi; "30 iş günü bekle, sonra heyet" sırasını benimsedi |
| 2. Karşı tarafın gözü, karşı tarafın avukatı | 14 gün cevabı yanlış ama kazanmak otomatik değil: arızanın kaynağı, talebin belirsizliği, ispat | m.10/1 karinesinin istisnası | Kısmen: "hakkı bitmedi" kabul; tek hakkı seçen yazılı talep ve hakem heyeti |
| 3. Hemen harekete geç, süre ve usul uzmanı | Bu hafta açık seçimli yeni yazılı talep, hakem heyetine hazırlık | Süre işler; 6 aylık karineyi bir son tarih gibi gördü | Kısmen: belge toplama ile talebi aynı haftada birleştirdi |
| 4. Önce hazırlan, delil uzmanı avukat | Birkaç gün ayırıp delil dosyasını tamamlayın, sonra talep | Dosyanın sağlamlığı sonucu belirler | Kısmen: "birkaç gün içinde" delil, sonra talep |
| 5. Uzlaşmacı, arabulucu (bağımsız) | Önce seçilen hakkı açıkça yazılı isteyin (gerekirse ihtarname), olmazsa heyet | Konuşarak çözüm | Kısmen: ihtarname düştü; kısa yazılı talep, 30 iş günü sonra heyet |

**Zıt çiftlerin çatışması:**
- **1 ↔ 2:** "Hak var" ile "hak var ama ispat ve talep belirsizliği riski" — Başkan 1'in çerçevesini belirleyici saydı, 2'nin karine istisnası uyarısını riskler bölümüne aldı.
- **3 ↔ 4:** Hız ile hazırlık — Başkan 3'ü üstün tuttu (delil toplamak saatler sürer, ispat yükü zaten satıcıda); 4'ün "tek hakkı bilinçli seç" katkısını korudu.
- **5 (bağımsız):** İhtarname önerisi kaynaksız bulundu ve reddedildi.
- **Uyarı:** Beş üye aynı çizgide birleşti ("30 iş günü bekle, sonra heyet"). Karşı Tez Raportörü bunun kanun metniyle uyuşmadığını gösterdi; Başkan çoğunluktan ayrıldı.

## D. Kararın Geçtiği Aşamalar

| Tur | Nihai Karar (özet) | 11 Yorumcu (Katılıyorum / Kısmen / Katılmıyorum) · Uzman / Denetçi | Son Yorum | Ne değişti |
|---|---|---|---|---|
| 0 | Araştırma Masaları A+B: ~18 kaynak (TKHK'nın 12 maddesi, 3 Yargıtay kararı, 3 ikincil), 3 masalar arası fark, 6 tuzak | — | — | — |
| 1 | Hakkınız bitmedi; delil sakla, tek hakkı seçen yazılı bildirim, dönme/indirimde 30 iş günü beklemeden heyet; itiraz, icra, kesinlik ve bireysel başvuru yol haritası | 7 / 4 / 0 · Uzman 4/0/0 · Denetçi 3/4/0 | UYUMLU, DÜZELTME ŞARTIYLA | — |
| 1 (düzeltme ara adımı) | Üç zorunlu düzeltme Başkan'ca kabul edildi | Kaynak Denetçisi 14: ONAYLIYORUM, yeni hata yok | Uzlaşı | 7. adım ve süre tablosu: itiraz tüketici mahkemesine; m.70/6 ikinci cümle tüketiciyi korur; aracı platform: m.48/6-d ve AYM K.2026/42 |

**Yorumcu tablosu (Tur 1):**

| No | Profil | Kör mü | KARAR | AĞIR HATA |
|---|---|---|---|---|
| 1 | Emekli ilk derece tüketici mahkemesi hâkimi | Hayır | Katılıyorum | Yok |
| 3 | Emekli Yargıtay üyesi | Hayır | Katılıyorum | Yok |
| 6 | Avukat, tüketici tarafı | Hayır | Katılıyorum | Yok |
| 7 | Avukat, satıcı tarafı | Hayır | Katılıyorum | Yok |
| 11 | Sonuç dayanağı denetçisi | Evet | Katılıyorum | Yok |
| 13 | Yargıtay içtihadı denetçisi | Evet | Katılıyorum | Yok |
| 14 | Süre ve usul denetçisi | Hayır | Kısmen | Var: itiraz mercii (heyete değil mahkemeye) |
| 15 | Mevzuat ve güncellik denetçisi | Evet | Kısmen | Var (sınırlı): m.70/6 ters aktarım; AYM künyesi |
| 17 | Karşı taraf denetçisi | Evet | Katılıyorum | Yok (AYM K.2026/42'yi buldu) |
| 18 | Çapraz kaynak denetçisi | Hayır | Kısmen | Var: itiraz mercii |
| 19 | Alıntı denetçisi | Evet | Kısmen | Yok (m.70/6 ters aktarım düzeltilmeli) |

Her Uzman Yorumcu cevabında DOĞRULAMA satırı var (dosyalarda); "Açılamadı" bildiren uzman olmadı.

## E. Yorumcular Başkanı'nın Duyurusu

Tam metin: `gecici/tur1-son-yorum.md`. SON YORUM: UYUMLU, DÜZELTME ŞARTIYLA. Gerekçe: Kararın yönü (14 gün = cayma; ayıp hakları 2 yıl; dönme/indirimde 30 iş günü yok; 4.000 TL'de heyet zorunlu, arabuluculuk yok) bütün yorumcularca kaynakla doğrulandı. Üç düzeltme Yorumcular Başkanı tarafından kanun metni açılarak doğrulandı. Küçük çekinceler: m.70/7 yalnızca tüketici aleyhine kararda; dönme ve indirim yalnızca satıcıya karşı; cayma süresinin başlangıcı yönetmelikte; 6 aylık karine ve bildirim kaydı; 186.000 TL yalnızca ikincil; kullanım hatası savunması. Okunmamış atıflar: Ticaret Bakanlığı sayfası (araç aktarımı), 2026 Tebliği'nin resmî metni, VUK m.107/A, TBK tazminat maddeleri, TKHK m.56, iki yönetmelik; hiçbiri bir adımın tek dayanağı değil.

## F. Uyuşmazlıklar ve Sebepleri

- **Tur 1 – Kurul içi:** Beş üyenin "30 iş günü bekle" sırası · **Kaynağı:** Karşı Tez Raportörü · **Sebep:** TKHK m.11/4 süreyi yalnızca onarım ve değiştirmeye bağlıyor, m.11/5 dönme ve indirimde "derhâl" iade diyor · **Başkanın cevabı:** Kısmen kabul; çoğunluktan ayrıldı, ama yeni seçimli bildirimi korudu.
- **Tur 1 – İtiraz 1:** 7. adım itirazı "kararı veren heyete" yönlendiriyordu · **Kaynağı:** Kaynak Denetçileri 14 ve 18 (kaynağı gören) · **Sebep:** TKHK m.70/3 ve dipnot 23: itiraz, heyetin bulunduğu yerdeki ya da tüketicinin yerleşim yerindeki tüketici mahkemesine yapılır · **Kurulun cevabı:** Kabul.
- **Tur 1 – İtiraz 2:** m.70/6 ikinci cümle tüketici için masraf riski diye aktarılmıştı · **Kaynağı:** Kör denetçiler 15 ve 19 · **Sebep:** Hüküm tüketici aleyhine yargılama gideri ve vekâlet ücretine hükmedilmesini yasaklıyor · **Kurulun cevabı:** Kabul.
- **Tur 1 – İtiraz 3:** Aracı platform ve AYM iptali yanlış künye ve fıkrayla anlatılmıştı · **Kaynağı:** Kör denetçiler 17 (AYM K.2026/42) ve 15 (dipnotun başka karara ait olduğu); 11, 14, 18, 19 (m.48/6-d istisnası) · **Kurulun cevabı:** Kabul; ⚔️ işareti kaldırıldı. Not: Ortak Kaynak Dosyası'ndaki bu hatayı kör denetçiler yakaladı.

## G. Gerçek Nihai Karar Nasıl Verildi

Belirleyici argümanlar: Üye 1'in "14 gün = cayma, ayıp hakları ayrı" çerçevesi (TKHK m.11, 12, 48/4; üç Yargıtay kararı); Karşı Tez Raportörü'nün 30 iş günü tespiti (m.11/4-5). Başkan iki "kurulun ortak hatası"nı açıkça düzeltti: 30 iş gününün her hakka uygulanması ve 6 aylık karinenin bir son tarih sanılması. Reddedilenler: önce birkaç gün delil toplama (kaynaksız), ihtarname (kaynaksız), "kullanım hatası savunması ciddi" (somut olgu yok; risk olarak kaldı). Yorumcu denetimi yol haritasının alternatif adımlarını (itiraz mercii, masraf, aracı platform) düzeltti; ana yön değişmedi.

## H. Son kontrol ve alıntı doğrulaması

- Ana oturum `madde_getir` ile TKHK m.10, 11, 12, 48, 68, 70, 73 (73/A dahil) metinlerini açtı; kararın ve raporun bütün kanun alıntıları birebir geçiyor.
- Yargıtay E.2024/425 alıntısı ("tüketici açısından bildirim yükümlülüğünü aramak yerinde değildir") `ictihat_ara` tam ifade aramasında E.2023/4007 ve E.2024/425 kararlarında bulundu.
- AYM norm denetimi listesi (`ictihat_ara`, mahkeme=norm) yeniden sorgulandı: E.2024/187 K.2026/42'nin konusu m.48/6-d'deki ibare; m.48/5 altında görünen dipnottaki kararın konusu m.47/A ve RG 30/4/2026 (+9 ay = 30/1/2027, dipnottaki yürürlük tarihiyle uyumlu). Bu ikinci kararın metni açılmadığı için raporda künyesi verilmedi.
- Rapora işlenen ayrıntı düzeltmeleri (tur açmayan): m.70/6 anlatımından kanunda geçmeyen "satıcının" sözü çıkarıldı (Denetçi 14 notu); m.70/7'nin yalnızca tüketici aleyhine kararda geçerli olduğu eklendi; dönme/indirimin yalnızca satıcıya karşı kullanıldığı eklendi (m.11/2); cayma süresinin başlangıcı ⚠️ işaretlendi; VUK m.107/A'ya doğrudan atıf yerine m.70/2'ye atıf yapıldı; Ticaret Bakanlığı sayfasına dayanan ayrıntılar 🟡 ve risklerde uyarıyla verildi; numarası yalnızca bir yorumcunun aktarımından bilinen bir Yargıtay kararı rapora alınmadı.
- Güncellik: m.68'deki parasal sınır her yıl güncelleniyor (dipnot); m.70/3'teki süre 7499 sayılı Kanunla "iki hafta" olarak değiştirilmiş (dipnot 24); m.48/6-d'deki istisna iptal edildi ama iptal henüz yürürlükte değil.
- Doğrulama Turu gerekmedi: hiçbir kaynak bir tavsiye adımını geçersiz kılmadı.
- Klasör bir Git deposu değil; `.gitignore` uyarısı gerekmedi.

## I. Süreçten sapmalar

- **0.6. adım soruları sorulmadı:** Kullanıcı talimatı gereği; bilinmeyen olgular Çerçeve Metni'nin VARSAYIMLAR satırına yazıldı (satıcı/aracı, garanti, 21.11 mesajının içeriği).
- **Kullanım limiti kesintisi:** Kurul Başkanı (opus) ajanı, kararını `tur1-nihai-karar.md` dosyasına eksiksiz yazdıktan sonra, tek satırlık dönüşünü vermeden 429 (5 saatlik limit) hatasıyla kesildi. Oturum limit yenilenince sürdürüldü; dosya bütün bölümleri ve son satırıyla kontrol edildi, Başkan yeniden başlatılmadı. Düzeltme isteği aynı ajana SendMessage ile gönderildi.
- **Saat yardımcısı:** Başlangıç saatini okumak için 1 `haiku` yardımcı ajan başlatıldı; ortamda komut satırı olmadığı için başarısız oldu (skill dışı ajan).
- **Kör indirme klasörü:** Kullanıcı talimatıyla `kor-indirme/`, ana geçici klasör `gecici/` ile aynı çalışma klasörü içinde. Adı ondan türetilmemiş ve kör denetçilere ana klasörün yolu verilmedi; ama aynı üst klasörde olduğu için listeleme ile ulaşılabilirdi. Kör denetçilerin OKUNAN DOSYALAR satırlarında yalnızca `kor-girdi-tur1.md` var (17 ayrıca kendi MCP çıktısını okudu).
- **Geçici klasör dışı kayıt:** Kurul Başkanı, Yorumcular Başkanı ve kör denetçi 17'nin `karar_getir` çağrılarında, AYM karar metni araç sınırını aştığı için MCP aracı tarafından oturumun araç çıktı klasörüne kaydedildi (ajanların kendi yazdığı dosya değil).
- **Ajan sayısı:** 24 yeni alt ajan (4 araştırmacı, 5 üye, 1 karşı tez, 1 Kurul Başkanı, 11 yorumcu, 1 Yorumcular Başkanı, 1 yardımcı) + 7 SendMessage devamı (5 tartışma, 1 Başkan düzeltmesi, 1 düzeltme kontrolü) = 31 çağrı (skill hesabı: ilk tur 28 + düzeltme ara adımı 2).
- **Profil uyarlaması:** Yorumcu profilleri tüketici hukukuna uyarlandı (ör. Uzman 1: ilk derece tüketici mahkemesi hâkimi).
- Arama sınırını aşan ya da sertifika denetimini kapatan ajan bildirilmedi. Web sayfalarında şüpheli içerik bildirilmedi.
- Metin özetlenmedi: üyeler, Başkan ve Yorumcular Başkanı bütün metinleri dosyadan tam okudu.
