# Kayıt: Dengeli Hukuk Kurulu test koşusu (çek / ciranta başvuru hakkı)

- Skill: hukuk-kurulu-dengeli 0.10.0 · Ortam: Claude Code · Model: claude-opus-5-5
- **Başlangıç saati:** alınamadı. **Bitiş saati:** alınamadı. Ne yürütücüde ne alt ajanlarda kabuk (Bash) aracı var; `date` çalıştırılamadı. Sistem tarihi: 2026-12-05. (Ajan süreleri toplamı aşağıda; duvar saati süresi bilinmiyor.)
- Çerçeve Metni'ndeki "bugünün tarihi": 2026-12-01 (kullanıcının verdiği).
- Harcama (oturumun bildirdiği USD sayacı): başlangıçta 0 $, rapor yazıldığında yaklaşık 26,2 $ (60 $ bütçe içinde).

## Turlar
- **Tur sayısı:** 1 (+ zorunlu düzeltme ara adımı; skill'e göre tur sayılmaz).
- **Tur 1 Son Yorum:** UYUMLU, DÜZELTME ŞARTIYLA · 10 Katılıyorum / 2 Kısmen / 0 Katılmıyorum · Uzman 4/0/0 · Denetçi 6/2/0 (Denetçi 14 ve 16 Kısmen).
- Zorunlu düzeltme: ihtiyati haciz hâlinde İİK 264/1-2 yedi günlük süreler; Kurul Başkanı kabul etti, Denetçi 14 onayladı (yeni hata yok).
- Sonuç: Uzlaşı sağlandı (1. turda, zorunlu düzeltmeyle). Kurul, kullanıcının öncülünü düzeltti: aynı yerde ödenecek çekte ibraz süresi on gün (TTK 796/1), son gün 12 Mart 2026; 25 Mart ibrazı geç, (C)'ye karşı kambiyo başvuru hakkı doğmadı.

## Alt ajanlar
| Grup | Yeni ajan | SendMessage ile devam |
|---|---|---|
| Yardımcı (saat; rol dışı, haiku) | 1 | 0 |
| Araştırma Masaları A+B | 6 | 0 |
| Kurul üyeleri (ilk görüş) | 6 | 0 |
| Kurul içi tartışma | 0 | 6 |
| Karşı Tez Raportörü | 1 | 0 |
| Kurul Başkanı | 1 | 1 (zorunlu düzeltme) |
| 12 Yorumcu (4 uzman, 4 denetçi, 4 kör) | 12 | 0 |
| Yorumcular Başkanı | 1 | 0 |
| Düzeltme kontrolü (Denetçi 14) | 0 | 1 |
| **Toplam** | **28** (kurul rolleri 27) | **8** |
Toplam ajan çağrısı: 36 (kurul rolleri için 35: skill'in ilk tur ≈33 tahmini + düzeltme ara adımının 2 çağrısı).

## Skill'den sapmalar
1. Kabuk aracı yok: `scripts/kelime-say.py` çalıştırılamadı; rapor kelimeleri şablondaki kurala göre elle, bölüm bölüm sayıldı (ilk taslak 1.262 → kısaltılmış 1.076 / 1.200; elle sayım hedefi 1.080). Saat kaydı alınamadı.
2. Saat almak için rol dışı bir yardımcı ajan, ayrı modelle (haiku) başlatıldı; başarısız oldu.
3. Kör denetçilerin indirme klasörü (`kor-indirme/`) çalışma klasörünün içinde, `gecici/`'nin kardeşiydi (kullanıcı talimatı; skill ayrı ve türetilmemiş bir klasör ister). Körlüğü korumak için kör denetçilere hiçbir dosya yolu verilmedi, okuma ve listeleme yasaklandı; dördü de "OKUNAN DOSYALAR: Yok" yazdı.
4. 0.C ve 0.6 soruları sorulmadı (kullanıcı talimatı); verilen kritik olgu cevapları kullanıldı, kalanlar "bilinmiyor" yazıldı.
5. Yürütücünün kullanıcıya verdiği ilerleme satırında kaynak sayısı yanlış yazıldı ("40 kaynak"); doğrusu 31 (13 mevzuat, 15 içtihat, 3 ikincil). Raporu etkilemez.
6. `.gitignore` kontrol edilemedi (dosya çalışma klasörünün dışında; kullanıcı klasör dışını okumayı yasakladı).
7. Ajanların arama sayıları tek tek denetlenmedi; sınır aşımı bildiren olmadı.
8. Okunmamış atıf (TTK 754-756) rapordan çıkarıldı; düzeltilmiş kararda Başkan'ın 12. HD 2024/534 hakkındaki "Daire süreyi durdurmadan saydı" ifadesi, Denetçi 14'ün notu üzerine rapora alınmadı (ayrıntı düzeltmesi, tur açılmadı).

## Çıktılar
- Rapor: `hukuk-kurulu-raporu-2026-12-01-cek-gec-ibraz.md`
- Süreç Dosyası: `hukuk-kurulu-raporu-2026-12-01-cek-gec-ibraz-surec.md`
- Ara metinler: `gecici/`, `kor-indirme/`
