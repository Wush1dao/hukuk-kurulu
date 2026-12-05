# Kayıt — Hukuk Kurulu koşusu (AYM kararlarının bağlayıcılığı)

- **Başlangıç saati:** 16:07:37 (zaman.txt)
- **Bitiş saati:** Alınamadı. Ana ajanda ve alt ajanlarda Bash ya da saat okuma aracı yoktu. Süreç, raporun yazıldığı 2026-12-05 tarihinde tamamlandı.
- **Skill:** hukuk-kurulu 0.8.0, Tam kurul
- **Kullanıcı tipi:** Akademisyen / öğrenci

## Turlar

**Tur sayısı:** 1 (düzeltme ara adımı tur sayılmaz).

**Tur 1:**
- **Son Yorum:** UYUMLU, DÜZELTME ŞARTIYLA
- **Sayılar:** 14 Katılıyorum / 5 Kısmen / 0 Katılmıyorum
  - Uzman: 10/0/0
  - Denetçi: 4/5/0
  - Kör denetçiler: 2 Katılıyorum, 3 Kısmen
- **Ağır hata:** Yok.
- **Zorunlu düzeltmeler:** 5. Kurul Başkanı hepsini kabul etti (5 kabul / 0 ret) ve 11 küçük çekinceyi uyguladı.
- **Düzeltme kontrolü:** Denetçi 14, ONAYLIYORUM.
- **Doğrulama Turu:** Açılmadı. Son kontrolde kararla çelişen bir kaynak çıkmadı.

## Alt ajanlar

**Yeni başlatılan alt ajan sayısı:** 38

| Rol | Sayı |
|---|---|
| Araştırma Masası (A1–A3, B1–B3) | 6 |
| Kurul Üyeleri | 10 |
| Karşı Tez Raportörü | 1 |
| Kurul Başkanı | 1 |
| Yorumcular (10 uzman + 9 denetçi; 5'i kör) | 19 |
| Yorumcular Başkanı | 1 |

**Sürdürülen ajan çağrıları (SendMessage):** 12

| Çağrı | Sayı |
|---|---|
| Kurul içi tartışma (10 üyeye) | 10 |
| Kurul Başkanı'nın düzeltmesi | 1 |
| Denetçi 14'ün düzeltme kontrolü | 1 |

**Toplam alt ajan çağrısı:** 50

**Maliyet (oturum bütçe sayacına göre):** Raporun yazılmasına kadar yaklaşık 32–33 USD.

## Skill'den sapmalar

Ayrıntısı Süreç Dosyası'nın I bölümünde.

1. Olgu soruları kullanıcıya sorulamadı (kullanıcının talimatı). Bilinmeyen olgular VARSAYIMLAR'a yazıldı.
2. Kör denetçilere Nihai Karar'ı isteme yapıştırmak yerine bir paket dosyasının yolu verildi (`kor-indirme/kor-paket-tur1.md`). Paket, Nihai Karar'ın kısmen kısaltılmış bir kopyasıydı.
3. `gecici/` ve `kor-indirme/` klasörleri çalışma klasörünün içinde tutuldu (kullanıcının talimatı).
4. Bazı kurul üyesi, uzman yorumcu ve denetçi profilleri anayasa hukukuna uyarlandı.
5. Bash yoktu; saat ölçülemedi.
6. İçtihat MCP aracı ve AYM siteleri erişilemedi. Bu yüzden birçok dayanak ikincil kaldı.
7. Kurul Başkanı düzeltme adımında küçük çekinceleri de uyguladı.
8. Arama sayıları ajan beyanına dayanır.
9. Son kontrolde K10 ve K12 alıntıları ana ajan tarafından yeniden açılmadı; denetçi doğrulamalarına dayanıldı. Anayasa m.152 ve m.153 ise ana ajan tarafından yeniden okundu.

## Çıktılar

- `hukuk-kurulu-raporu-2026-12-05-aym-karar-baglayiciligi.md`
- `hukuk-kurulu-raporu-2026-12-05-aym-karar-baglayiciligi-surec.md`
