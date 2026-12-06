# Koşu kaydı — hukuk-kurulu-t2 (Test 2, Soru 2: internetten alınan ayıplı süpürge)

## Saatler (yerel saat, Europe/Sarajevo)
- **Başlangıç:** yaklaşık 06:22. Ortamda komut satırı (Bash) yok; saat doğrudan okunamadı. İlk zamanlayıcı kaydı 06:24:45'i gösterdi ("06:45:00, 1215 sn sonra"); skill başlangıcı bundan birkaç dakika önce.
- **Kesinti:** Kurul Başkanı adımında 5 saatlik kullanım limiti (HTTP 429) doldu; limit 10:50'de yenilendi ve süreç bundan sonra sürdürüldü.
- **Bitiş:** yaklaşık 11:08 (zamanlayıcı kaydı "12:08:00, 3567 sn sonra").
- Etkin çalışma süresi (kesinti hariç): ölçülemedi; yaklaşık 40-50 dakika (tahmin; alt ajan süreleri toplamı yaklaşık 26 dakika, çoğu paralel).

## Turlar
- **Tur sayısı:** 1 (+ 1 düzeltme ara adımı; tur sayılmaz). Doğrulama Turu açılmadı.
- **Tur 1 Son Yorum:** UYUMLU, DÜZELTME ŞARTIYLA
- **Tur 1 sayılar:** Katılıyorum 7 / Kısmen 4 / Katılmıyorum 0 · Uzman 4/0/0 · Denetçi 3/4/0
- **Düzeltme ara adımı:** Kurul Başkanı 3 zorunlu düzeltmenin 3'ünü kabul etti; Kaynak Denetçisi 14: ONAYLIYORUM, yeni hata yok.
- **Sonuç:** Uzlaşı sağlandı (1. turda, zorunlu düzeltmeyle).

## Alt ajanlar
- **Yeni başlatılan alt ajan:** 24
  - 4 araştırmacı (sonnet), 5 kurul üyesi (sonnet), 1 Karşı Tez Raportörü (sonnet), 1 Kurul Başkanı (opus), 4 Uzman Yorumcu (sonnet), 7 Kaynak Denetçisi (opus; 5'i kör), 1 Yorumcular Başkanı (opus), 1 saat yardımcısı (haiku, skill dışı, başarısız)
- **SendMessage ile devam ettirilen çağrı:** 7 (5 kurul içi tartışma, 1 Başkan düzeltmesi, 1 düzeltme kontrolü)
- **Toplam alt ajan çağrısı:** 31 (skill kademesi 30 + 1 yardımcı)
- Kesinti nedeniyle yeniden başlatılan ajan: 0 (Kurul Başkanı kararını kesintiden önce eksiksiz dosyaya yazmıştı).

## Skill'den sapmalar
1. **Kullanım limiti kesintisi:** Kurul Başkanı (Tur 1) ajanı, kararını `gecici/tur1-nihai-karar.md` dosyasına eksiksiz yazdıktan sonra, tek satırlık dönüşünü vermeden 429 hatasıyla kesildi. Limit yenilenince geçici klasördeki dosyalara bakılarak kalınan yer belirlendi; karar dosyası bölüm bölüm kontrol edildi (bütün başlıklar ve OKUNAN DOSYALAR satırı mevcut), ajan yeniden başlatılmadı. Sonraki düzeltme isteği aynı ajana SendMessage ile gönderildi.
2. **0.6. adım (kritik olgu soruları) sorulmadı:** Kullanıcı talimatıyla; bilinmeyen olgular Çerçeve Metni'nin VARSAYIMLAR satırına yazıldı.
3. **Saat yardımcısı ajanı:** Başlangıç saatini okumak için skill dışı 1 haiku ajanı başlatıldı; Bash olmadığı için başarısız oldu. Saatler zamanlayıcı (ScheduleWakeup) kayıtlarından türetildi.
4. **Kör indirme klasörü:** Kullanıcı talimatıyla `kor-indirme/`, `gecici/` ile aynı çalışma klasörünün içinde (skill "ana klasörün dışında" diyor). Kör denetçilere ana klasörün yolu verilmedi; OKUNAN DOSYALAR satırlarında yalnızca `kor-girdi-tur1.md` var.
5. **Geçici klasör dışı kayıt:** AYM karar metni araç sınırını aştığı için `karar_getir` MCP aracı tarafından oturumun araç çıktı klasörüne kaydedildi (Kurul Başkanı, Yorumcular Başkanı, kör denetçi 17). Ajanların kendi yazdığı dosya değil.
6. **Profil uyarlaması:** Yorumcu profilleri tüketici hukukuna uyarlandı (skill buna izin veriyor).
7. **Son kontrolde ayrıntı düzeltmeleri (tur açmadı):** m.70/6 anlatımından kanunda geçmeyen "satıcının" sözü çıkarıldı; m.70/7, m.11/2 ve cayma başlangıcı çekinceleri eklendi; okunmamış atıflar (bir Yargıtay kararı numarası, AYM K.2026/35 künyesi) rapora alınmadı.

## Çıktılar
- Rapor: `hukuk-kurulu-raporu-2026-12-01-internet-alisverisi-ayipli-mal.md`
- Süreç Dosyası: `hukuk-kurulu-raporu-2026-12-01-internet-alisverisi-ayipli-mal-surec.md`
- Ara dosyalar: `gecici/`, `kor-indirme/`
