# Koşu kaydı: Hızlı Hukuk Kurulu (skill 0.10.0) · tüketici / arızalı süpürge

- **Başlangıç saati:** ölçülemedi. Yürütücüde ve alt ajanlarda komut (Bash) aracı yoktu; `date` çalıştırılamadı. Oturum tarihi (sistem): 2026-12-05. Çerçeve'deki "bugün": 2026-12-01.
- **Bitiş saati:** ölçülemedi (aynı neden).
- **Tur sayısı:** 1 tam tur + 1 düzeltme ara adımı (skill'e göre tur sayılmaz). Doğrulama Turu yok.
- **Tur 1 Son Yorum:** UYUMLU, DÜZELTME ŞARTIYLA · 2 Katılıyorum / 4 Kısmen / 0 Katılmıyorum · Uzman 2/0/0 · Denetçi 0/4/0.
  - 3 zorunlu düzeltme: itiraz mercii (Denetçi 14), AYM E.2024/187 K.2026/42 eksikliği ve yanlış dipnot (kör Denetçi 11, 13, 15), azami tamir süresi listesinin dayanağı (Uzman 3). Kurul Başkanı üçünü de kabul etti; Denetçi 14 değişen adımları onayladı (yeni hata yok).
- **Başlatılan alt ajan sayısı:** 16 (Araştırma 3, Kurul Üyesi 4, Karşı Tez 1, Kurul Başkanı 1, Yorumcu 6, Yorumcular Başkanı 1). Ek olarak 2 SendMessage devamı (Kurul Başkanı: düzeltmeler; Denetçi 14: düzeltme kontrolü); yeni ajan başlatılmadı.
- **Harcama (oturumun bildirdiği USD bütçe sayacı):** rapor yazımına kadar yaklaşık 19 $ (30 $ bütçeden).
- **Çıktılar:** `hukuk-kurulu-raporu-2026-12-01-arizali-supurge.md` (539 / 600 kelime, elle sayıldı), `hukuk-kurulu-raporu-2026-12-01-arizali-supurge-surec.md`, ara metinler `gecici/` ve `kor-indirme/`.

## Skill'den sapmalar
1. Geçici klasör (`gecici/`) ve kör indirme klasörü (`kor-indirme/`) kullanıcı talimatıyla çalışma klasöründe; skill bunu önermiyor. Kör denetçilere yerel dosya okumama talimatı verildi; üçü de Kaynak Dosyası'nı okumadığını bildirdi.
2. 0.6 adımında kullanıcıya soru sorulmadı (talimat gereği); bilinmeyenler varsayım yazıldı, karar koşullu.
3. `scripts/kelime-say.py` çalıştırılamadı (Bash yok); elle sayım, hedef ≤540 (yüzde 90 payı).
4. Düzeltme kontrolünü yalnızca Denetçi 14 yaptı; Düzeltme 2'yi öneren kör denetçilerden biri ayrıca çağrılmadı.
5. Araştırmacı 1'e süre ölçümü için `date` çalıştırma talimatı eklendi (rolüne ek, Bash olmadığı için sonuç vermedi).
6. Rapor 600 kelimeye sığsın diye tavsiye tablosu kısaltıldı; 8 adımın hepsi korundu, ayrıntı Süreç Dosyası ve `gecici/tur1-nihai-karar-duzeltilmis.md` dosyasında.
7. Klasör dışındaki `.gitignore` kontrol edilmedi ("klasör dışını okuma" talimatı).

## Gözlem
- Kaynak Dosyası'ndaki hatalı bilgiyi (m.48 dipnotunun pazar yeri kuralına ait sanılması) ve atlanan AYM iptal kararını (K.2026/42) yalnızca üç kör denetçi yakaladı; kör olmayan denetçiler ve uzmanlar kaçırdı. Hızlı kademede kör denetçilerin işlevi bu koşuda doğrulandı.
