# 0.10.0 testi: yürütücünün çıktısını azaltmak (2026-12-05/06)

**Amaç:** Doğruluğa dokunmadan token tasarrufu. 0.8.0 ölçümünde en pahalı kalem yürütücüydü (ana ajan). Yürütücünün çıktısı token başına en pahalı kalemdir: girişin 5 katı fiyatına faturalanır ve sonraki her istekte bağlamda yeniden okunur.

**İki değişiklik:**
- **a) Rol istemini bir kez yaz.** Aynı şablonu kullanan ajanlarda (araştırmacılar, üyeler, Uzman Yorumcular, kör olmayan Kaynak Denetçileri) şablon tur başına bir kez dosyaya yazılır. Ajana yalnızca kendine özgü bilgi ve dosyanın yolu verilir.
- **b) Kör girdi dosyası.** Kör denetçilerin ortak istemi, Çerçeve Metni ve Nihai Karar, kör indirme klasöründe tek bir dosyaya bir kez yazılır. Kopyanın tam olduğu denetlenir. Eskiden bu metin her kör denetçinin istemine ayrı ayrı yapıştırılıyordu.

## Yöntem
- **Ortam:** [0.8.0 testindeki](../test-0.8.0/SONUC.md) gibi, worker'a benzetilmiş sade bir ortam: [kos.sh](kos.sh), [mcp.json](mcp.json). Model Opus 5.5, çaba seviyesi yüksek, Bash kapalı, yalnızca mevzuat ve içtihat MCP'leri açık.
- **Sorular:** 0.8.0 ile aynı girdiler: Hızlı Q2, Dengeli Q4, Tam Q5.
- **Koşular:**
  - **a:** Yalnızca (a) değişikliğiyle üç kademe.
  - **b:** (a) ve (b) birlikte, Hızlı ve Tam. İlk b denemesi Claude kullanım limitine takılıp yarıda kaldı; limit sıfırlanınca yeniden çalıştırıldı. Yarım koşular kayda alınmadı.
- **Ölçüm:** [scripts/maliyet-analiz.py](../../scripts/maliyet-analiz.py).
- **Puanlama:** [gece testi anahtarı](../gece-testi/ANAHTAR.md).

## Maliyet ($)

| | 0.8.0 | 0.10.0-a | 0.10.0-b |
|---|---|---|---|
| **Hızlı, toplam** | 13,63 | 19,85 | 17,31 |
| Hızlı, yürütücü | 4,70 | 7,22 | **6,06** |
| Hızlı, alt ajanlar | 8,48 | 12,55 | 11,14 |
| **Dengeli, toplam** | 27,60 | 26,61 | — |
| Dengeli, yürütücü | 7,25 | 7,81 | — |
| **Tam, toplam** | 33,12 | 47,20 | 50,54 |
| Tam, yürütücü | 8,36 | 10,92 | **8,73** |
| Tam, alt ajanlar | 23,29 | 35,86 | 41,24 |

**Kör denetçi istemlerinin toplam uzunluğu (karakter):**

| | 0.10.0-a | 0.10.0-b |
|---|---|---|
| Hızlı (3 kör denetçi) | 119.071 | 1.587 |
| Tam (5 kör denetçi) | 206.689 | 9.164 |

Ham dökümler her koşunun klasöründe (`rol-dokumu.txt`).

## Ne oldu
1. **(a) çalıştı.** Üye ve yorumcu istemleri ajan başına 400–700 karaktere indi.
2. **(a) tek başına maliyeti düşürmedi.** Yürütücü bu koşularda kör denetçilere metni yapıştırma kuralına uydu (0.8.0'da uymamıştı, bkz. 0.8.0 bulgu 2). Aynı uzun metni her kör denetçiye ayrı ayrı yazdı; yürütücünün maliyeti bu yüzden arttı.
3. **(b) yürütücüyü ucuzlattı.** 0.10.0-a'ya göre yürütücü Hızlı'da %16, Tam'da %20 ucuzladı. Tam'da yürütücü 0.8.0 düzeyine (8,36 $) döndü. 0.8.0'daki düzey kör denetçi kuralı çiğnenerek tutturulmuştu; şimdi kurala uyularak tutturuldu.
4. **Toplam maliyet alt ajanlarda arttı.** Bunun büyük nedeni içtihat MCP'sinin bu kez çalışması. 0.8.0'da `ictihat_ara` her çağrıda zaman aşımına uğruyordu. Şimdi araştırmacılar kararları resmî metinden okuyor (Tam'da ajan başına 12 arama); okunan tam karar metinleri önbelleğe yazılıyor. Bu, kaynak gücünü artıran bir değişikliktir ve doğruluğa dokunmadan azaltılamaz. Alt ajan maliyeti aynı soruda koşudan koşuya da değişiyor (Tam: 35,86 → 41,24 $).
5. **Sonuç:** Doğruluğa dokunmadan elde edilebilen tasarruf yürütücüdedir ve koşu başına yaklaşık 1–2 $ tutar. Toplam faturayı asıl belirleyen alt ajanlardır, yani okunan kaynak miktarı ve ajan sayısıdır.

## Körlük
Her iki b koşusunda kör denetçilerin bütün dosya işlemleri incelendi. Hiçbiri ana geçici klasörü okumadı, listelemedi ya da istemlerinde onun yolunu almadı. Okudukları tek girdi kendi `kor-girdi-tur1.md` dosyalarıydı.

## Kalite (cevap anahtarına göre)

| Koşu | ZORUNLU | Not |
|---|---|---|
| Hızlı a (Q2) | 3/3 | Yanlış öncül ilk satırda düzeltildi. Uzunluk 539/600 |
| Hızlı b (Q2) | 3/3 | Yanlış öncül ilk satırda düzeltildi; m.10/1, m.11/1, m.12/1 alıntılı. Uzunluk 539/600 |
| Dengeli a (Q4) | 3/3 | On gün, 12 Mart, m.808 nedeniyle başvuru hakkı kaybı; üç yıl (m.814); m.732/3. Uzunluk 1.076/1.200 |
| Tam a (Q5) | 3/3 | Fıkra hâlâ yürürlükte; m.153 gerekçe ile hükmü ayırmıyor; geriye yürümezlik; K.1995/60 ve m.153/4 |
| Tam b (Q5) | 3/3 | Aynı noktalar; m.153/2 de anıldı |

Kelime sınırları ilk kez bütün kısa kademelerde tuttu (0.9.0'ın sayım kuralı).

## Sınırlar
- Her kademe için tek soru; b için Hızlı ve Tam, birer koşu. Alt ajan maliyetindeki koşudan koşuya oynama, yürütücüdeki tasarruftan büyük. Bu yüzden toplam rakamlar değişikliğin etkisini tek başına göstermez; etki yürütücü satırında ve kör istem uzunluğunda okunmalıdır.
- Dengeli b koşusu yapılmadı. Değişiklik üç kademede aynıdır.
- Dolar rakamları liste fiyatıyla hesaplanmış eşdeğer maliyettir (koşular abonelikle yapıldı).
