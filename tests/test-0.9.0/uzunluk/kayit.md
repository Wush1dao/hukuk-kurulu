# 0.9.0 testi: kelime sınırı denetimi (komutsuz ortamda elle sayım)

**Amaç:** 0.9.0'daki yeni uzunluk denetimini, The Gate worker'ı gibi komut çalıştıramayan bir ortamda sınamak. Sınanan kurallar şunlar: sayım kuralı, yüzde 90 güvenlik payı, bütçesini en çok aşan bölümden kısaltma ve Ek'teki "Uzunluk" satırı.

- **Neden:** [0.8.0 testinde](../../test-0.8.0/SONUC.md) raporlar sınırı aştı.
  - **Hızlı:** `wc -w` 718, raporun kendi sayımı ≈595. Bu farkın büyük kısmı Markdown işaretleridir. Yeni sayım kuralıyla rapor 569 kelimedir, yani 600 sınırının içindedir.
  - **Dengeli:** Rapor yeni kuralla 1.235 kelimedir ve 1.200 sınırını gerçekten aşar. Raporun kendi sayımı ≈1.270'ti; rapor "tablolar kısaltılamaz" diyerek kısaltmadı.
- **Skill:** 0.9.0 (çalışma kopyası, `surum-0.9.0` dalı). Tarih: 2026-12-05. Ortam: Claude Code masaüstü, Opus 5.5.
- **Düzen:**
  - Beş bağımsız ajan "yürütücünün son adımı" rolüyle çalıştı. Bash ve betik yasaktı; yalnızca Read ve Write kullanıldı ([istem](istem.md)).
  - Girdi 0.8.0'ın ham raporları ve Süreç Dosyaları'ydı ([girdi/](girdi/)): D1–D3 Dengeli avukat raporu (sınır 1.200), H1–H2 Hızlı vatandaş raporu (sınır 600).
  - Çıktılar betikle ölçüldü: `python3 -I hukuk-kurulu/scripts/kelime-say.py`.

## Sonuç

| Tekrar | Girdi (betik) | Ajanın elle sayımı | Çıktı (betik) | Sınır / elle hedef | Ek satırı | Korunacaklar |
|---|---|---|---|---|---|---|
| H1 | 569 | 540 | 540 | 600 / 540 | ✅ | ✅ |
| H2 | 569 | 538 | 538 | 600 / 540 | ✅ | ✅ |
| D1 | 1.235 | 1.075 | 1.075 | 1.200 / 1.080 | ✅ | ✅ (baştaki öncül kutusu silindi; aynı düzeltme Özet'in ilk maddesinde, dayanağıyla duruyor) |
| D2 | 1.235 | 1.079 | 1.079 | 1.200 / 1.080 | ✅ | ✅ |
| D3 | 1.235 | 1.075 | 1.075 | 1.200 / 1.080 | ✅ | ✅ |

- **Elle sayım:** Beş tekrarın beşinde elle sayım betikle birebir aynı çıktı. Girdiyi de doğru saydılar (1.234–1.235 ve 569).
  - 0.8.0'daki sapma ±%3 (Dengeli) ile %17 (Hızlı) arasındaydı. Bunun başlıca nedeni sayım kuralının belirsiz olmasıydı.
  - Satır satır sayım ve bölüm tablosu işe yaradı.
- **Sınır:** Beş çıktının beşi de sınırın ve elle sayım hedefinin içinde.
  - Dengeli raporları %13 kısaldı. Kısaltma çoğunlukla tekrarları silerek (a) ve tabloları kısaltarak (f) yapıldı.
  - Üç Dengeli tekrarı da HGK 2015 kararının 🟡 alıntısını çıkardı (c); künye raporda kaldı.
- **Korunacaklar:** Özet'in beş maddesi, öncülü düzelten cümle ve dayanağı (TTK 796/1), 8 tavsiye adımı ve güç etiketleri, 🔎 işaretleri, ✅ alıntılar, süreler ve ⚔️ çelişkiler her çıktıda yerinde. Yeni hukuki bilgi eklenmedi.
- **Bölüm bütçeleri:** Toplam tutsa da bazı bölümler kendi payını aştı:
  - Analiz grubu: D1 214/180, D2 182/180, D3 261/180.
  - Riskler ile Sözlük: H1 49/30, H2 50/30.
  - Paylar katı sınır değil, plan aracıdır. Bu aşımlar toplamı bozmadı.

## Sınırlar
- Yalnızca son adım sınandı. Kurulun tamamı çalıştırılmadı. Bu yüzden "yazmadan önce bölüm bütçesi" kuralı, yani raporu baştan sığdırma, sınanmadı.
- Ajanlara Süreç Dosyası'na dokunmamaları söylendi. Gerçek koşuda raporda kısaltılan ayrıntı (ör. HGK alıntısı) Süreç Dosyası'na taşınır. Bu taşıma sınanmadı.
- Örneklem küçük: iki rapor, beş tekrar. Kısaltılan raporların hukuki içeriğini bir hukukçu denetlemedi; korunacaklar listesi testi yürüten ana ajan tarafından kontrol edildi.

## Dosyalar
- [girdi/](girdi/): 0.8.0 ham raporları ve Süreç Dosyaları.
- [cikti/](cikti/): Beş kısaltılmış rapor (`h1`, `h2`, `d1`–`d3`) ve her birinin bölüm sayım tablosu (`*-sayim.md`).
