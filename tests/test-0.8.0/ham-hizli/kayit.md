# Kayıt — Hızlı Hukuk Kurulu (tüketici / ayıplı süpürge)

- Başlangıç saati: 16:07:37 (zaman.txt)
- Bitiş saati: ölçülemedi — oturumda Bash/saat aracı yok. (Raporun yazıldığı an; yaklaşık değer bile uydurulmadı.)
- Tur sayısı: 1 (+ 1 düzeltme ara adımı, tur sayılmaz)
- Tur 1 Son Yorum: UYUMLU, DÜZELTME ŞARTIYLA · Sayılar: 4 Katılıyorum / 2 Kısmen / 0 Katılmıyorum · Uzman 2/0/0 · Denetçi 2/2/0
- Düzeltme kontrolü (Denetçi 14): ONAYLIYORUM
- Başlatılan alt ajan sayısı: 16 (3 araştırmacı + 4 üye + 1 Karşı Tez + 1 Kurul Başkanı + 6 yorumcu + 1 Yorumcular Başkanı). Ayrıca 2 devam mesajı (SendMessage): Kurul Başkanı (zorunlu düzeltme), Denetçi 14 (düzeltme kontrolü). Toplam 18 ajan çağrısı.
- Çıktılar: hukuk-kurulu-raporu-2026-12-01-ayipli-supurge.md, hukuk-kurulu-raporu-2026-12-01-ayipli-supurge-surec.md; ara dosyalar gecici/ ve kor-indirme/ içinde.

## Skill'den sapmalar
1. İçtihat MCP aracı tüm ajanlarda yanıt vermedi; web'e dönüldü, karar tam metni okunamadı.
2. Kör denetçi indirme klasörü (kor-indirme/) kullanıcı talimatıyla çalışma klasöründe; skill ana klasörden türetilmemiş, çalışma klasörü dışı bir yer ister.
3. Kelime sayısı `wc -w` yerine elle sayıldı (≈595/600), Bash yok.
4. 0.6. adım soruları sorulmadı (çalışma notu); bilinmeyenler varsayıma yazıldı.
5. Onay yeniden alınmadı (kullanıcı önceden onayladı).
6. Yürütücü, Denetçi 14'ün düzeltme kontrolündeki küçük notu ("tek hak" uyarısı ✅ değil ⚠️ Çıkarım) raporda doğrudan uyguladı (6. adımdaki "ayrıntı düzeltmesi" kuralı).
