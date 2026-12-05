# Katkı Rehberi

Hukuk Kurulu'na katkı vermek istediğiniz için teşekkürler. Bu projede **doğruluk, hızdan ve maliyetten önce gelir.**

## En değerli katkılar

1. **Hata bildirimi.** Bir raporda yanlış hukuki bilgi bulduysanız "Hatalı ya da eksik tavsiye" şablonuyla Issue açın. Kaynak gösterin. Onaylanan her hata test setine eklenir.
2. **Hukukçu incelemesi.** Avukat, hâkim, savcı ya da akademisyenseniz `tests/` içindeki soruların cevap anahtarını ve örnek raporları inceleyin. İncelemeniz README'deki "İnceleyenler" bölümüne adınızla (isterseniz) eklenir.
3. **Yeni test sorusu.** Cevabı resmî kaynakla kesin olarak gösterilebilen, tuzak içeren sorular. Biçim için `tests/test-seti.md` dosyasına bakın.
4. **Kurul profili önerisi.** `hukuk-kurulu/references/kurullar.md` dosyasındaki profiller için öneriler.

## Kurallar

- **Gizlilik:** Gerçek dosya bilgisi, isim, T.C. kimlik no. ya da gerçek bir kullanıcının raporunu asla eklemeyin.
- **Kaynak:** Hukuki bir iddia içeren her değişiklik bir kaynak göstermelidir (mevzuat.gov.tr, Resmî Gazete, karar arama siteleri).
- **Test:** `SKILL.md` ya da `references/` dosyalarında davranışı değiştiren her değişiklikten sonra test seti yeniden çalıştırılmalıdır. Çalıştıramadıysanız PR açıklamasında belirtin.
- **Üç kademe, tek kaynak:** Temel kuralları, İnternet Kuralları'nı, `references/` ve `scripts/` dosyalarını yalnızca `hukuk-kurulu/` içinde değiştirin; sonra `python3 -I scripts/kademeleri-esitle.py` çalıştırın. PR'dan önce `python3 -I scripts/kademeleri-esitle.py --kontrol` "Üç kademe eşit." demelidir.
- **Sürüm:** Yeni bir sürümde üç `SKILL.md`'nin başındaki `Sürüm:` satırını ve `CHANGELOG.md`'yi birlikte güncelleyin.
- **Güvenlik:** Skill dosyalarına komut çalıştıran ya da veri gönderen içerik eklemeyin. Tek istisna `scripts/kelime-say.py`'dir: yalnızca verilen rapor dosyasını okur ve sayar; ağa çıkmaz, dosya yazmaz, başka komut çalıştırmaz. Ona bu sınırları aşan bir şey eklemeyin. PR'lar bir skill güvenlik tarayıcısıyla taranır.
- **Sadece tavsiye:** Skill'in dilekçe, karar taslağı veya sözleşme yazmasını sağlayan değişiklikler kabul edilmez.
