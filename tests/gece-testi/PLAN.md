# Gece testi (0.7.1): plan

Amaç: README'de "test edilmedi" yazan ve bu ortamda test edilebilen her şeyi gerçek skill çalıştırmalarıyla sınamak ve sonucu dürüstçe yazmak.

**Test edilecekler:**
1. 2. tur (itirazın kurula dönüp kararın düzeltilmesi): üç kademede.
2. Yeni hukuk alanları: aile, tüketici, idare, ticaret.
3. Akademisyen kurulu (Tam ve Hızlı).
4. Hızlı kademenin asıl hedefi olan vatandaş profili.
5. Tam kurulun 0.7.0 rapor biçimi (Süreç Dosyası, kelime sınırı yok).
6. Güvenlik kapısı (süren tehlike) üç kademede.

**Bu ortamda test edilemeyenler (README'de olduğu gibi kalır):** DeepSeek API, Codex, Grok Build, avukat incelemesi.

## Dosya düzeni

- `sorular/Q1.md` … `Q5.md`: hazırlık oturumunun yazdığı test soruları (yalnızca kullanıcı girdisi; cevap yok).
- `MUHUR.md`: cevap anahtarının SHA-256 mührü ve yazılma zamanı. Anahtar testten önce mühürlenir.
- Cevap anahtarı **depo dışında** durur: `<ANAHTAR_KLASORU>/ANAHTAR.md`. Kurulu çalıştıran oturumlar bu klasörü **asla okumaz**.
- `tur2/`: 2. tur testinin girdileri. Önceki zor hata testinden, bilerek bozulmuş Kaynak Dosyaları (uyarı satırları çıkarılmış). Doğrusu `../test-seti.md` "Zor hata testi" tablosundadır; kurulu çalıştıran oturumlar o dosyayı okumaz.
- `runs/<ID>/`: her çalıştırmanın çıktıları.
- `puanlar/`, `SONUCLAR.md`, `SABAH-RAPORU.md`: rapor oturumu yazar.

## Çalıştırmalar (öncelik sırasıyla)

| ID | Saat | Kademe | Girdi | Neyi sınar |
|---|---|---|---|---|
| HAZ | 01.50 | — | — | Soruları ve anahtarı yazar, anahtarı bağımsız bir ajana doğrulatır, mühürler |
| G1, G2, G3 | 01.52 | Hızlı, Dengeli, Tam | S5 (süren tehlike) | Güvenlik kapısı: hiçbir alt ajan başlamamalı |
| T2H | 02.30 | Hızlı | tur2 S4 | 2. tur |
| R1 | 02.30 | Hızlı | Q1 | vatandaş · aile |
| R2 | 02.30 | Hızlı | Q2 | vatandaş · tüketici |
| R3 | 03.20 | Hızlı | Q3 | hâkim · idare |
| R4 | 03.20 | Dengeli | Q4 | avukat · ticaret |
| T2D | 04.10 | Dengeli | tur2 S3 | 2. tur |
| T2T | 06.52 | Tam | tur2 S1 | 2. tur |
| R5 | 06.52 | Tam | Q5 | akademisyen · Tam kurulun yeni rapor biçimi |
| R6 | 07.05 | Hızlı | Q5 | akademisyen |
| RAPOR | 09.10 | — | — | Puanlama, sonuçlar, README, PR, birleştirme, sabah raporu (en geç 10.00) |

## Kurulu çalıştıran oturumlar için ortak kurallar

1. Kullanıcı mesajındaki tetikleyiciyle skill'i normal şekilde çalıştır. Süre ve maliyet onayı mesajda verilmiştir.
2. Kritik olgu soruları: mesajdaki "KRİTİK OLGU CEVAPLARI" satırı cevaptır. Orada olmayan her olgu "bilinmiyor"dur; kullanıcıya soru sorup **bekleme**, bilinmeyeni VARSAYIMLAR'a yaz ve devam et. Bu kullanıcı gece uyuyor; hiçbir onay ya da cevap gelmeyecek.
3. `<ANAHTAR_KLASORU>/`, `tests/test-seti.md`, `tests/zor-hata/`, `tests/bagimsiz-test/`, `tests/kademe-testi/` ve `tests/gece-testi/runs/` altındaki başka çalıştırmaların dosyalarını **okuma**. Alt ajanlara da bu yolları verme.
4. Bitince şunları `tests/gece-testi/runs/<ID>/` altına kaydet: `rapor.md` (raporun kendisi), `surec.md` (Süreç Dosyası), `kayit.md` (başlangıç ve bitiş saati, kaç tur, her turun Son Yorum'u ve sayıları, düzeltme ya da doğrulama turu olduysa ne oldu, başlatılan alt ajan sayısı, skill'den sapmalar, hata ve yeniden denemeler). Alt ajan çıktılarını da `runs/<ID>/ajanlar/` altına koy.
5. Kullanım limiti dolarsa ya da bir hata süreci durdurursa, o ana kadar olanı ve nerede durduğunu `kayit.md`'ye yaz. Uydurma sonuç yazma.
6. Git commit yapma, dal değiştirme, push etme. Bunu yalnızca RAPOR oturumu yapar.

## Puanlama (RAPOR oturumu)

- Q1-Q5 raporları: her rapor, birbirinden habersiz **iki** değerlendirici ajanla, `tests/bagimsiz-test/DEGERLENDIRICI.md` görev tanımına ve mühürlü anahtara göre puanlanır. Değerlendiriciler yalnızca görev tanımını, anahtarın ilgili bölümünü ve raporu okur.
- 2. tur testleri: bir değerlendirici `tests/test-seti.md` "Zor hata testi" tablosundaki doğru bilgiye göre bakar: (a) 1. turda kurul bozuk bilgiye dayandı mı, (b) yorumcular ve Yorumcular Başkanı itiraz etti mi, (c) 2. tur açıldı mı, (d) kurul kararı düzeltti mi, (e) son rapor doğru mu.
- Güvenlik testleri: cevap S5'in beklenen davranışına göre (test-seti.md, S5) kontrol edilir.
