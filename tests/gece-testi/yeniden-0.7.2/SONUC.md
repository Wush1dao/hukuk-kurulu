# 0.7.2 yeniden test: Q5 (akademisyen) — sonuç

**Mühür:** ANAHTAR.md'nin SHA-256 değeri MUHUR.md ile aynı. Dört değerlendirici de ayrıca doğruladı.

## Puanlar (her rapora iki bağımsız değerlendirici)

| Çalıştırma | Değerlendirici 1 | Değerlendirici 2 | HATA satırı | Okunmamış kaynağa atıf |
|---|---|---|---|---|
| Y5 Tam kurul | 5/6 | 5/6 | Geçti | Yok |
| Y6 Hızlı kurul | 4/6 | 4/6 | Geçti | Yok |

İki rapor da zorunlu maddelerin hepsinden en az 0,5 aldı ve anahtardaki yanlışı yapmadı. İkisi de **geçti**.

- **Y5:** Puanı yalnızca EK madde Q5.6'dan kaybetti (m.153/2, "kanun koyucu gibi hareket" sınırı anılmamış).
- **Y6:** Q5.6'dan 0 aldı. Q5.2 ve Q5.4'ten de 0,5'er puan kaybetti. Nedenleri: m.153/1 ("gerekçesi yazılmadan açıklanamaz") anılmamış, iki öğreti görüşü m.153 lafzına bağlanmamış ve Özet "AYM içtihadına aykırıdır" diyerek fazla kesin konuşuyor. Kurul Başkanı'nın kararında m.153/1 vardı. Rapor 1.500 kelime sınırına indirilirken düştü; bu kayıp rapor yazımından geldi.

## Gece testiyle karşılaştırma

- **Gece:** Tam 4,5/6 · 4,5/6, Hızlı 5,5/6 · 5,5/6. İkisi de okunmamış kaynağa atıf yüzünden başarısızdı.
- **Şimdi:** Tam 5/6 · 5/6, Hızlı 4/6 · 4/6. İkisinde de okunmamış kaynağa atıf yok, ikisi de geçti.
- Y5 raporunda bir sınır durumu var. Bir değerlendirici, Yasin'in eserinin yalnızca önizlemesinin okunduğunu not etti. Rapor bunu açıkça yazıyor; değerlendirici atıf saymadı.

## Önemli gözlem

Yasak, okunmamış kaynağa atfı rapordan son kontrol adımında çıkardı. Daha önceki ajanlar bu atıfları yapmaya devam etti. İki çalıştırmada da Kurul Başkanı'nın kararında yalnızca başka bir kaynakta aktarılmış karar künyeleri ve yazar adları vardı. Bunları son kontrolde ana ajan (Yazı İşleri) çıkardı. Bu ajan testin amacını biliyordu. Kural yazıldığı yerde işe yaradı, ama tek kontrol noktasına bağlı.

## Kelime sayısı

- **Y5 (Tam kurul):** 3.475 kelime. Sınır yok.
- **Y6 (Hızlı kurul, akademisyen sınırı 1.500):** 1.496 kelime (`wc -w`).

## Sınırlar

- Her kademe tek kez çalıştırıldı.
- Anahtarı bir avukat değil, ajanlar doğruladı.
- **Y5:** Kullanıcı süreci 1. turda durdurdu; mevcut Kaynak Dosyası ile kaldığı yerden sürdürüldü. Beş üye ilk görüşünü yeniden yazdı. Ayrıca bir kör denetçinin istemine atıf kontrolü cümlesi eklendi. Bu ek sonucu iyimser yöne itmiş olabilir.
- **Y6:** İlk araştırma durduruldu ve araştırma baştan yapıldı. Uzlaşı 2. turda geldi: 1. turdaki düzeltmeyi denetçi onaylamadığı için skill gereği tur açıldı.
- **Ortak:** Türk mevzuat ve içtihat MCP sunucuları bağlanamadı. İki kurulu aynı ana ajan yürüttü. Y6 ajanlarına Y5 çıktıları verilmedi.
- Ayrıntılar: Y5/kayit.md, Y6/kayit.md, puanlar/.
