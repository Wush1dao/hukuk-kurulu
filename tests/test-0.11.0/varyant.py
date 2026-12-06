"""Tam kurulun test varyantlarını üretir: t1 (azaltılmış ajan sayısı, hepsi ana model) ve
t2 (aynı sayılar, rol bazlı model). Canlı skill dosyalarına dokunmaz; çıktı: <hedef>/<ad>/.
Kullanım: python3 -I varyant.py <depo kökü> <hedef klasör>"""
import os, shutil, sys

kok, hedef = sys.argv[1], sys.argv[2]
kaynak = os.path.join(kok, "hukuk-kurulu")

def degistir(metin, eski, yeni, adet=1):
    n = metin.count(eski)
    if n != adet:
        raise SystemExit(f"BEKLENMEYEN SAYI ({n} != {adet}): {eski[:90]!r}")
    return metin.replace(eski, yeni)

SECIM = """
**Bu test kademesinin kadrosu (kurullar.md'deki 10 üye / 19 yorumcu listelerinden seçilir; bu bölüm o dosyadaki sayıların önüne geçer):**

| Kullanıcı tipi | Kurul üyeleri (numaralar kurullar.md'dekidir) |
|---|---|
| Hâkim / Savcı | 1↔2, 5↔6 ve bağımsız üye 3 |
| Avukat | 1↔2, 5↔6 ve bağımsız üye 7 |
| Akademisyen / Öğrenci | 3↔4, 5↔6 ve bağımsız üye 1 |
| Hukukçu olmayan vatandaş | 1↔2, 7↔8 ve bağımsız üye 3 |

Bağımsız üyenin zıt eşi yoktur; istemindeki "Zıt eşin" satırına "Zıt eşin yok; kurulun çoğunluğuna karşı kendi bakışını savun." yaz. Üyeleri 1-5 diye numarala ve raporda kurullar.md'deki unvanlarını kullan.

**Yorumcular (11):** Uzman Yorumcular **1, 3, 6, 7**; kaynağı gören Kaynak Denetçileri **14, 18**; kör Kaynak Denetçileri **11, 13, 15, 17, 19**. Profiller kurullar.md'nin sonundaki listededir. Rapor şablonundaki ve kurullar.md'deki "10 üye", "19 yorumcu" gibi ifadeleri bu kadroya göre uygula.
"""

def t1(m):
    m = degistir(m, "name: hukuk-kurulu\n", "name: hukuk-kurulu-t1\n")
    i = m.index("description: "); j = m.index("\n", i)
    m = m[:i] + 'description: "TEST KOPYASI (0.11.0 maliyet testi, Test 1): Tam kurulun azaltılmış kadrolu sürümü: 4 araştırmacı (2 masa × 2), 5 kurul üyesi ve kurul içi tartışma, Karşı Tez, Kurul Başkanı, 11 yorumcu (4 uzman, 2 kaynağı gören ve 5 kör denetçi) ve Yorumcular Başkanı. Yalnızca /hukuk-kurulu-t1 ile açıkça çağrıldığında kullan."' + m[j:]
    m = degistir(m, "Sürüm: 0.10.0", "Sürüm: 0.10.0-t1 (test kopyası: yalnızca ajan sayıları değişti)")
    m = degistir(m, "2. **Birbirine zıt düşünen 10 uzman**", "2. **Birbirine zıt düşünen 5 uzman**")
    m = degistir(m, "3. **19 bağımsız yorumcu** kararı denetler. Bunlardan 9'u", "3. **11 bağımsız yorumcu** kararı denetler. Bunlardan 7'si")
    m = degistir(m, "yaklaşık 48 alt ajan çağrısı ve 3-4 milyon token, sonraki her tur 32 çağrı ve 2-2,5 milyon token harcar.",
                 "yaklaşık 28 alt ajan çağrısı, sonraki her tur 19 çağrı harcar (test kopyası; token ve dolar ölçülmedi).")
    m = degistir(m, "| Araştırma Masası | 6 (2 bağımsız masa × 3) |", "| Araştırma Masası | 4 (2 bağımsız masa × 2) |")
    m = degistir(m, "| Kurul Üyeleri | 10 |", "| Kurul Üyeleri | 5 |")
    m = degistir(m, "Ayrı alt ajanlar, 5 zıt çift halinde.", "Ayrı alt ajanlar, 2 zıt çift ve 1 bağımsız üye.")
    m = degistir(m, "| Uzman Yorumcular | 10 |", "| Uzman Yorumcular | 4 |")
    m = degistir(m, "| Kaynak Denetçileri | 9 (5'i kör) |", "| Kaynak Denetçileri | 7 (5'i kör) |")
    m = degistir(m, "| ✅ En fazla 5 arama | 19 yorumu tartar", "| ✅ En fazla 5 arama | 11 yorumu tartar")
    # kadro tablosunu roller tablosundan sonra ekle
    m = degistir(m, "\n**Neden arama sayısı sınırlı?**", SECIM + "\n**Neden arama sayısı sınırlı?**")
    m = degistir(m, "Bu yüzden 19 yorumcu tek grupta", "Bu yüzden 11 yorumcu tek grupta")
    m = degistir(m, "(6 alt ajan, paralel)", "(4 alt ajan, paralel)")
    m = degistir(m, "Her masada aşağıdaki 3 araştırmacı vardır. 6 araştırmacıyı", "Her masada aşağıdaki 2 araştırmacı vardır. 4 araştırmacıyı")
    m = degistir(m, "Dosyada bir hata varsa 30'dan fazla ajan", "Dosyada bir hata varsa 20'den fazla ajan")
    i = m.index("| **1. Mevzuat araştırmacısı** |"); j = m.index("\n\nİstem:", i)
    m = m[:i] + ("| **1. Mevzuat ve güncellik araştırmacısı** | İlgili kanun maddelerinin **yürürlükteki hâli**: son değişiklikler, AYM iptalleri, geçici maddeler, ilgili süreler. Ayrıca soruya **başka alanlardan dokunan normlar** (Anayasa, AİHS, özel kanunlar, ceza ya da idari yaptırım, vergi, kişisel veriler) ve bunların bu olaya **hangi yolla** uygulandığı. Son 2 yıldaki kanun değişiklikleri, kaçırılması kolay süreler ve usul şartları (ör. dava şartı arabuluculuk) |\n"
                 "| **2. İçtihat ve uygulama araştırmacısı** | Yargıtay, Danıştay, AYM ve AİHM'in bu konudaki yerleşik çizgisi. Özellikle **bu olayda akla gelebilecek stratejilerin mahkemelerce kabul edilip edilmediği**. Son 2 yıldaki önemli yeni kararlar, bu konuda **sık yapılan hatalar** ve yanlış bilinenler, **uygulamadaki pratik tuzaklar** (ör. dosyanın UYAP/e-Devlet'te görünüp görünmediği, masrafın ve vekâlet ücretinin kime yükleneceği, başvurunun hangi merciye ve hangi yolla yapılacağı) |") + m[j:]
    m = degistir(m, "Altı sonucu tek bir", "Dört sonucu tek bir")
    m = degistir(m, "(10 alt ajan, paralel)", "(5 alt ajan, paralel)")
    m = degistir(m, "10 üyeyi **aynı anda** başlat (Claude Code'da tek mesajda 10 Agent çağrısı; diğer ortamlarda 10 paralel alt ajan)",
                 "5 üyeyi **aynı anda** başlat (Claude Code'da tek mesajda 5 Agent çağrısı; diğer ortamlarda 5 paralel alt ajan)")
    m = degistir(m, "**diğer 9 üyenin görüşünü", "**diğer 4 üyenin görüşünü")
    m = degistir(m, "10 üye aynı Kaynak Dosyası'yla", "5 üye aynı Kaynak Dosyası'yla")
    m = degistir(m, "**A. 19 Yorumcu (19 ayrı alt ajan, tek grupta paralel).**", "**A. 11 Yorumcu (11 ayrı alt ajan, tek grupta paralel).**")
    m = degistir(m, "listede: 10 Uzman Yorumcu ve 9 Kaynak Denetçisi (5'i kör).", "listede; bu kademede seçilenler yukarıdaki kadro bölümünde: 4 Uzman Yorumcu ve 7 Kaynak Denetçisi (5'i kör).")
    m = degistir(m, "(1 alt ajan, 19 yorumcu bittikten sonra).** 19 yorumu", "(1 alt ajan, 11 yorumcu bittikten sonra).** 11 yorumu")
    m = degistir(m, "19 bağımsız yorumcunun (10 Uzman Yorumcu, 9 Kaynak Denetçisi;", "11 bağımsız yorumcunun (4 Uzman Yorumcu: 1, 3, 6, 7; 7 Kaynak Denetçisi: 14, 18 ve kör olan")
    m = degistir(m, "(a) En az 13 yorumcu", "(a) En az 8 yorumcu")
    m = degistir(m, "10 kurul üyesine gönder", "5 kurul üyesine gönder")
    m = degistir(m, "19 yorumcu inceliyor", "11 yorumcu inceliyor")
    m = degistir(m, "(12 katılıyor / 7 katılmıyor)", "(7 katılıyor / 4 katılmıyor)")
    m = degistir(m, "Araştırma Masaları (6), kurul üyeleri (10) ve yorumcular (19)", "Araştırma Masaları (4), kurul üyeleri (5) ve yorumcular (11)")
    m = degistir(m, "6 araştırmacı + 10 ilk görüş + 10 tartışma cevabı + Karşı Tez Raportörü + Başkan + 19 yorumcu + Yorumcular Başkanı = 48 ajan çağrısı, yaklaşık 3-4 milyon token",
                 "4 araştırmacı + 5 ilk görüş + 5 tartışma cevabı + Karşı Tez Raportörü + Başkan + 11 yorumcu + Yorumcular Başkanı = 28 ajan çağrısı")
    m = degistir(m, "10 + 1 + 1 + 19 + 1 = 32 ajan çağrısı, yaklaşık 2-2,5 milyon token", "5 + 1 + 1 + 11 + 1 = 19 ajan çağrısı")
    return m

T2_MODEL = """**Model (bu test kopyasında rol bazlı):** Agent aracının `model` parametresiyle şu dağılımı **her çağrıda** uygula; hiçbir rolü bu tablonun dışına çıkarma:

| Rol | `model` |
|---|---|
| Araştırmacılar, Kurul Üyeleri (ilk görüş ve tartışma), Karşı Tez Raportörü, Uzman Yorumcular | `"sonnet"` |
| Kurul Başkanı (düzeltme dahil), Kaynak Denetçileri (kör olanlar dahil, düzeltme kontrolü dahil), Yorumcular Başkanı | `"opus"` |

Kaynak Dosyası'nı birleştirme, son kontrol ve rapor senin (ana oturumun, Opus) işindir. Raporun Ek'inde ve Süreç Dosyası'nda bu model dağılımını yaz."""

def t2(m):
    m = t1(m)
    m = degistir(m, "name: hukuk-kurulu-t1\n", "name: hukuk-kurulu-t2\n")
    m = degistir(m, "Test 1): Tam kurulun azaltılmış kadrolu sürümü:", "Test 2): Tam kurulun azaltılmış kadrolu ve rol bazlı modelli sürümü:")
    m = degistir(m, "/hukuk-kurulu-t1 ile", "/hukuk-kurulu-t2 ile")
    m = degistir(m, "Sürüm: 0.10.0-t1 (test kopyası: yalnızca ajan sayıları değişti)", "Sürüm: 0.10.0-t2 (test kopyası: ajan sayıları ve rol bazlı model)")
    i = m.index("**Model:** Hiçbir ajan için ayrı bir model seçme"); j = m.index("\n", i)
    m = m[:i] + T2_MODEL + m[j:]
    return m

for ad, f in (("hukuk-kurulu-t1", t1), ("hukuk-kurulu-t2", t2)):
    d = os.path.join(hedef, ad)
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(kaynak, d)
    yol = os.path.join(d, "SKILL.md")
    yeni = f(open(yol, encoding="utf-8").read())
    open(yol, "w", encoding="utf-8").write(yeni)
    print("yazıldı", yol)
