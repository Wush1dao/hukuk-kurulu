# Değişiklik Günlüğü

## 0.6.0 (2026-11-30)
- **Doğrulama kuralı keskinleşti:** uzmanlar ve denetçiler dayanağın yalnızca yayımlandığını değil, içeriğini (madde metni, hüküm fıkrası, "iptaline" mi "reddine" mi) okur; künye alıntı sayılmaz. (D testinde Z3'ü kaçıran 4 uzmanın hepsi yalnızca yayım bilgisine bakmıştı.)
- **Daha kısa raporlar:** her profil en fazla 250 kelimelik bir Özet'le başlar; kelime bütçeleri (vatandaş 800, avukat 1.500, hâkim 1.800, akademisyen 2.500); kurul süreci Ek'e taşındı. (Bağımsız değerlendiriciler 3.000–4.300 kelimelik raporları fazla uzun buldu.)
- **Türk hukuku MCP araçları:** `turk-hukuku-mevzuat` ve `turk-hukuku-ictihat` (açık kaynak, yerel) varsa ajanlar kanun maddelerini ve kararları resmî tam metinden okur. README'ye sabit sürümle kurulum eklendi.

- **Bağımsız test 2** (`tests/bagimsiz-test-2/`): MCP araçlarıyla, 2026 değişikliği HMK 109/4 üzerine; E 4,5/5, F 5/5 · 4,5/5; kurulsuz karşılaştırmada tam kurul biraz daha iyi; ✅ oranı %56–73.
- GitHub: `hatali-tavsiye` ve `oneri` etiketleri, Discussions ve Issue sayfasında Discussions bağlantısı.

## 0.5.0 (2026-11-30)
- **Platformdan bağımsız talimatlar:** skill artık Claude Code'a özgü araç adlarına bağlı değil; Codex (OpenAI), Grok Build ve DeepSeek API'siyle Claude Code için kurulum talimatları eklendi. Bu ortamlar **henüz test edilmedi.**
- **Çalışma ortamı şartı:** bağımsız alt ajan, web araması ve sayfa okuma yoksa (ör. sohbet uygulamaları) skill kurulu toplamaz ve rolleri tek sohbette canlandırmaz; kullanıcıya nedenini söyler.
- **Bağımsız test** (`tests/bagimsiz-test/`): önceden mühürlü anahtar, ayrı oturumlarda habersiz çalışan kurul, iki bağımsız değerlendirici. 3/3 yanlış öncül düzeltildi.
- **Zor hata testi 0.5.0 ile tekrarlandı** (`tests/zor-hata/sonuclar-0.5.0/`): yakalama 19/57 → 51/57; bağımsız sayımcılarla doğrulandı.
- **Eşzamanlılık sınırı düşük ortamlar:** ajanlar partiler hâlinde çalışır; bir partinin cevapları sonrakine verilmez.

## 0.4.0 (2026-11-30)
Zor hata testinin sonuçlarına göre (bkz. `tests/sonuclar.md`, bölüm 3). **Bu sürüm henüz ayrıca test edilmedi.**
- **Kör denetçi sayısı 3'ten 5'e çıktı:** 2 uzman yorumcu (doçent ve arabulucu) kör denetçiye çevrildi. Toplam yine 19: 10 uzman + 9 denetçi (5'i kör). Gerekçe: kör denetçiler 9/9, uzmanlar 4/36.
- **Yeni numaralandırma:** uzmanlar 1–10, denetçiler 11–19; kör denetçiler 11, 13, 15, 17, 19. Yeni kör roller: 11 sonuç dayanağı denetçisi, 19 alıntı denetçisi.
- **Uzmanlara zorunlu doğrulama araması:** Her uzman önce kararın sonucunu belirleyen dayanağı Kaynak Dosyası'ndan değil kaynağın kendisinden açar; cevaba DOĞRULAMA satırı eklendi (1 zorunlu + en fazla 1 ek arama).
- **Yorumcular Başkanı'na uyarı:** kör denetçilerin kaynaklı itirazlarına ve DOĞRULAMA satırlarına özellikle bakar; çoğunluğun yan bir soruna yığılabileceğini gözetir (zor hata testindeki sürü etkisi).
- Maliyet tahmini: ilk tur ~2,7–3,3M, sonraki turlar ~2,2M token (yaklaşık %5–10 artış).

## 0.3.0 (2026-11-30)
- **İki bağımsız Araştırma Masası** (2 × 3 araştırmacı). Masalar arası farklar ⚔️ olarak işaretlenir.
- **Kör Kaynak Denetçileri** (13, 15, 17): Kaynak Dosyası'nı görmeden kararı sıfırdan sınar.
- **Alıntı doğrulaması:** ✅ her dayanakta kaynaktan birebir kısa alıntı; son kontrolde alıntılar sayfada doğrulanır.
- **Tam metin erişimi:** Türk mevzuatı/içtihadı için MCP aracı varsa önce o kullanılır.
- **Yargı mensupları için:** "Nihai Değerlendirme" dili, Yorum Seçenekleri tablosu, kritik adımlarda resmî dayanak ölçütü.
- **Kullanıcı tipine göre rapor profilleri** (vatandaş kısa, akademisyen ayrıntılı).
- **Gizlilik Kontrolü** adımı.
- Model kuralı: bütün ajanlar ana oturumun modelini kullanır; maliyet için doğruluktan ödün verilmez.
- `tests/` test seti (4 soru + ekim deneyi), eşik analizi betiği, kalibrasyon ölçümü, GitHub Issue/PR şablonları.
- Testten sonra: yargı mensubu ölçütü (c), yalnız alıntı eksikliğinde tur açmaz; son kontrolde düzeltilir.
- Zor hata testi eklendi (`tests/zor-hata/`): Kaynak Dosyası'na konan 3 uydurma "resmî" bilginin 3'ü de yakalandı; kör denetçiler 9/9.

## 0.2.0 (2026-11-29)
- `⚠️ Çıkarım` etiketi ve Kaynak Dosyası'nda bulgu/çıkarım ayrımı.
- Kritik olguların kurul öncesinde kullanıcıya sorulması (0.6. adım).
- Süre ve tarih kuralı (sürenin başladığı olay ve kontrol belgesi).
- 🔎 "Avukata doğrulatın" uyarısı ve Terimler Sözlüğü.

## 0.1.0 (2026-11-29)
- İlk sürüm: Araştırma Masası, 10 kişilik kurul + Başkan, 19 bağımsız yorumcu + Yorumcular Başkanı, en fazla 10 tur, Doğrulama Turu.
