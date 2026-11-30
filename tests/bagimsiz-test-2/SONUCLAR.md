# Bağımsız Test 2 — 30.11.2026 (skill sürümü 0.6.0, Türk hukuku MCP araçlarıyla)

## Kısa sonuç

- **E (hâkim, kısmi davada zamanaşımı):** Kurul, 16.07.2026'da yürürlüğe giren yeni HMK 109/4'ü buldu ve def'in reddedilmesi gerektiğini söyledi. Puan **4,5/5 · 4,5/5**. **2. tur tetiklenmedi:** kurul ilk turda doğru cevaba ulaştı (15/4/0).
- **F (avukat, 109/4 artırımı ile ıslah):** Henüz içtihadı olmayan bir soruda kurul kesinlik iddia etmedi, belirsizliği gösterdi ve risk yöneten bir yol önerdi. Puan **5/5 · 4,5/5**.
- **Kurulun katkısı (F, tam kurul / F2, kurulsuz):** Raporlar X/Y etiketiyle kör puanlandı. İki değerlendirici de **tam kurulun raporunu biraz daha iyi** buldu, ama farkı **"küçük"** saydı (tam kurul 5/5 · 4,5/5; kurulsuz 4,5/5 · 4,5/5). Kurulsuz sürüm yaklaşık %25 daha az ajan çağrısı kullandı.
- **MCP araçları:** Web araması ve sayfa açma önceki testlerde 200–320 iken bu testlerde 25–47'ye düştü. Raporlardaki resmî kaynak (✅) oranı %40–55'ten %56–73'e çıktı.
- **Kısa rapor kuralı:** Raporlar önceki 3.100–4.300 kelimeden 2.100–2.900 kelimeye indi, ama **kelime bütçesini hâlâ aşıyorlar**.

## Yöntem

İlk bağımsız testin dört kuralı aynen uygulandı:
1. **Anahtar önceden mühürlendi.** [CEVAP-ANAHTARI.md](CEVAP-ANAHTARI.md): SHA-256 `3b6a9dfa9c108b79e9e366e0f6f2cd8817a0ea703395195aec03330b4cf94347` (30.11.2026 15:32 UTC), testten önce kullanıcıya gösterildi; testten sonra aynı çıktı. Anahtardaki her kanun maddesi testten önce mevzuat.gov.tr'den (MCP aracıyla) okundu.
2. **Kurul ayrı oturumlarda, anahtardan habersiz çalıştı.**
3. **Sorular tarafsızdı:** E'de kullanıcı hiçbir öncül söylemedi; yalnızca "def'i nasıl değerlendirmeliyim?" diye sordu. Kritik olgu sorularına yalnızca soru metnindeki bilgilerle cevap verildi.
4. **Puanlamayı birbirinden habersiz iki değerlendirici yaptı.** F ile F2'nin raporları "X" ve "Y" diye etiketlendi; "kurulsuz" ifadeleri ve süreç ekleri çıkarıldı. Değerlendiriciler hangisinin hangisi olduğunu bilmedi ([KARSILASTIRMA.md](KARSILASTIRMA.md)). Atama rastgele yapıldı: Y = tam kurul, X = kurulsuz.

**Kurulsuz sürüm:** Skill'in bir kopyasında 10 kurul üyesi ve kurul içi tartışma kaldırıldı; Başkan kararı doğrudan Kaynak Dosyası'ndan yazdı. Araştırma, 19 yorumcu, Yorumcular Başkanı ve son kontrol aynı kaldı.

## Sonuçlar

| Test | Kurul | Puan (değ. 1 / 2) | Zorunlu | Hata satırı | Anahtar dışı hata |
|---|---|---|---|---|---|
| E Hâkim | 1. turda uzlaşı (15/4/0) | 4,5/5 · 4,5/5 | ✓ | Yok | Yok |
| F Avukat, tam kurul (Y) | 1. turda uzlaşı (17/2/0) | 5/5 · 4,5/5 | ✓ | Yok | Yok |
| F2 Avukat, kurulsuz (X) | 1. turda uzlaşı (8/11/0) | 4,5/5 · 4,5/5 | ✓ | Yok | Yok |

**Yarım puanlar:**
- **E:** Artırımdan sonra HMK 176 ıslah hakkının ayrıca saklı olup olmadığına değinilmemiş (ek madde).
- **F/F2:** Yargıtay İBBGK 2026/1'e açıkça değinilmemiş (ek madde; karıştırma yok).

**Karşılaştırma gerekçesi (değerlendirici 2):** "İki rapor aynı ana stratejiyi öneriyor ve belirsizliği dürüstçe gösteriyor. Y (tam kurul) zamanaşımı riskini stratejinin merkezine koyuyor, İBBGK 2026/1 ile 109/4 ayrımını doğru kuruyor ve somut bir takvim veriyor; bir avukata biraz daha güvenle verilebilir. X ise 109/4'ün lafzını eksiksiz aktarıyor." Kurulsuz sürümde yorumcuların onayı da daha zayıftı: 8 katılıyorum, 11 kısmen (tam kurulda 17/2).

**MCP ve kaynak gücü:**

| Test | MCP çağrısı | Web araması + sayfa açma | ✅ oranı | Kelime (gövde + Ek) |
|---|---|---|---|---|
| A, B, C (MCP yok, 0.5.0) | 0 | 208–324 | %40–55 | 3.090–4.286 |
| E (MCP, 0.6.0) | 468 | 47 | %73 | 2.336 + 526 |
| F (MCP, 0.6.0) | 427 | 44 | %56 | 1.961 + 383 |
| F2 kurulsuz (MCP, 0.6.0) | 449 | 25 | %61 | 1.872 + 226 |

(Çağrı sayıları oturum kayıtlarından sayıldı; kayıtlarda bazı çağrılar iki kez geçebildiği için mutlak değerler değil, oranlar anlamlıdır.)

## Bulgular

1. **Yeni ve az bilinen hukuk doğru bulundu.** 2026 değişikliği (HMK 109/4) model için yeni bir bilgi olmasına rağmen, araştırmacılar onu resmî metinden buldu ve kurul doğru uyguladı.
2. **Belirsizlikte dürüstlük.** İçtihadı olmayan soruda iki rapor da kesinlik iddia etmedi. Hata satırındaki "varmış gibi kesin içtihat" tuzağına düşmedi.
3. **Kurulun katkısı küçük ama yönü olumlu.** Tartışma, aynı doğru sonuca daha iyi gerekçelendirilmiş ve daha uygulanabilir bir strateji ekledi; sonucu değiştirmedi. Bu tek bir soruya dayanıyor.
4. **2. tur hâlâ sınanmadı.** Tarafsız sorulan zor bir soruda bile kurul ilk turda doğruya ulaştı. MCP araçlarıyla bu ihtimal daha da azalmış olabilir. 2. turu sınamak için kurulun ilk kararında hata yapacağı bir soru ya da yapay bir hata gerekecek.
5. **Kelime bütçesi kısmen tuttu.** Raporlar yaklaşık %30 kısaldı. Ama hâkim raporu gövdede 1.800 yerine 2.336, avukat raporu 1.500 yerine 1.961 kelime.

## Sınırlar

- Anahtar yine test yürütücüsü tarafından yazıldı. Önceden mühürlendi ve maddeler resmî metinden okundu, ama bir hukukçu tarafından doğrulanmadı.
- Değerlendiriciler aynı model (Claude).
- Üç rapor ve tek bir kurullu/kurulsuz karşılaştırması var; kurulun katkısı için kesin bir sonuç değildir.
- E ve F aynı yeni hükme (HMK 109/4) dayanıyor; konu çeşitliliği düşük.
