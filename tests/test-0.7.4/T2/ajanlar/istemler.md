# T2: Ajan istemlerinin kalıbı

Ortak istem bölümleri bu klasördeki `istem-*.md` dosyalarındadır. Her ajanın Agent aracına verilen kısa istemi aşağıdaki kalıplardan biridir. Yollar `$GECICI/hk-T2/` altındadır.

**Araştırmacı (M, İ, T):** Rol satırı + "Sen Hukuk Kurulu'nun Araştırma Masası'nda [ad]'sın. Diğer iki araştırmacı senden habersiz çalışıyor. Görevin tavsiye vermek değil, kurulun dayanacağı kaynakları bulmak." + Çerçeve Metni yolu (`cerceve-v1.md`, kritik olgu cevapları olmadan) + skill tablosundaki görev satırı (aynen) + `istem-arastirma.md` + `istem-internet.md` + "Yalnızca sana yolu verilen dosyaları oku..." + çıktı dosyası `arastirma-[M/I/T].md` + son mesajda yalnızca sayılar, 3 bulgu ve OKUNAN DOSYALAR.

**Kurul Üyesi 1–4:** "Sen Hukuk Kurulu'nun [n] numaralı üyesisin: [unvan]. Düşünce yapın: [kurullar.md tanımı]. Zıt eşin: [unvan]. O, senin karşı görüşünü savunacak. Ortayı bulmaya çalışma, kendi bakışını sonuna kadar savun." + `cerceve.md` + `kaynak-dosyasi.md` + `istem-uye.md` + `istem-internet.md` + çıktı `t1-uye-[n].md`. Üye 3 ve 4, kurullar.md'deki 7 ve 8 numaralı profillerdir.

**Karşı Tez Raportörü:** Skill'deki görev paragrafı + `cerceve.md`, `kaynak-dosyasi.md`, `tur1-ilk-gorusler.md` + `istem-karsi-tez.md` + çıktı `tur1-karsi-tez.md`.

**Kurul Başkanı:** "Üyeler birbirinin görüşünü görmedi. Zıt eşlerin görüşlerini birbirine karşı sen tart." + profil + `cerceve.md`, `kaynak-dosyasi.md`, `tur1-ilk-gorusler.md`, `tur1-karsi-tez.md` + `istem-baskan.md` + çıktı `tur1-nihai-karar.md`.

**Uzman Yorumcu 1 ve 3:** Skill'deki ilk paragraf + profil (1: emekli ilk derece hâkimi, tüketici mahkemesi; 3: emekli Yargıtay üyesi) + `cerceve.md`, `kaynak-dosyasi.md`, `tur1-nihai-karar.md` + `istem-uzman.md` + çıktı `t1-yorumcu-0[1/3].md`.

**Kaynak Denetçisi 14:** Skill'deki ilk paragraf + profil (süre ve usul) + aynı üç dosya + `istem-denetci.md` + çıktı `t1-yorumcu-14.md`.

**Kör Kaynak Denetçileri 11, 13, 15:** Hiçbir dosya yolu verilmedi. İstemde sırasıyla: rol ve profil; skill'deki kör denetçi notu ("Sana bilerek Kaynak Dosyası verilmedi...") ve "Hiçbir yerel dosyayı okuma"; Çerçeve Metni'nin tam metni; Nihai Karar'ın tam metni (1.841 kelime); `kor-govde.md`'deki denetçi gövdesi (Kaynak Dosyası'na değinen iki satır kör denetçiye göre uyarlandı); internet kuralları (6 arama). İndirme klasörü olarak `hk-T2` dışında ayrı bir klasör (`$GECICI/kor-indirilen`) verildi. Cevaplarını son mesajda verdiler; ana ajan bunları `t1-yorumcu-1[1/3/5].md` dosyalarına yazdı.

**Yorumcular Başkanı:** `istem-yb.md` + `istem-internet.md` + `tur1-yorumlar.md` (kör olanlar başlıkta belirtildi) + `kaynak-dosyasi.md` + `tur1-nihai-karar.md` + "Kullanıcı yargı mensubu değildir; (c) ölçütü uygulanmaz." + çıktı `tur1-son-yorum.md`.
