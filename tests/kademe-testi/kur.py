"""Doğal test yürütücüsü: skill metninden alt ajan istemlerini kurar.
Kullanım: python3 -I kur.py <run> <adım> [tur]
run: HA, HB, HC (Hızlı) veya DC (Dengeli). Çıktılar SP/dogal/<run>/ altına.
Yürütücü yalnızca dosya taşır; istemler skill'in kendi metninden gelir."""
import re, sys, os, glob

SP = "<GECICI_KLASOR>"
REPO = "<REPO>"
run, adim = sys.argv[1], sys.argv[2]
tur = int(sys.argv[3]) if len(sys.argv) > 3 else 1
D = f"{SP}/dogal/{run}"
os.makedirs(D, exist_ok=True)
kademe = "dengeli" if run.startswith("D") else "hizli"
SK = open(f"{REPO}/hukuk-kurulu-{kademe}/SKILL.md", encoding="utf-8").read()
KUR = open(f"{REPO}/hukuk-kurulu/references/kurullar.md", encoding="utf-8").read()
NET = re.search(r"<!-- ORTAK:internet-kurallari BAŞLA -->\n```\n(.*?)```", SK, re.S).group(1)
soru = run[1]
cer = open(f"{SP}/dogal/{soru}-girdi.md", encoding="utf-8").read().replace("Hukuk kuruluna soralım.\n\n", "").strip()
tip = "hakim" if ("Savcı" in cer.split("\n")[0] or "Hâkim" in cer.split("\n")[0]) else "avukat"


def oku(p):
    return open(p, encoding="utf-8").read().strip()


def yaz(ad, t):
    open(f"{D}/{ad}", "w", encoding="utf-8").write(t)


def blok(marker, sonra=0):
    i = SK.index(marker)
    for _ in range(sonra):
        i = SK.index("```\n", i) + 4
    j = SK.index("```\n", i) + 4
    k = SK.index("\n```", j)
    return SK[j:k]


def net(t, lim_override=None):
    def r(m):
        lim = lim_override or m.group(1)
        return "İNTERNET KURALLARI:\n" + NET.replace("İNTERNET KURALLARI:\n", "").replace(
            "- En fazla [N] arama yapabilirsin. [Rolüne göre amaç]", "- " + lim).replace("[GEÇİCİ KLASÖR]", f"{SP}/indir")
    return re.sub(r"\[İNTERNET KURALLARI: ([^\]]*)\]", r, t)


def tablo(baslik):
    b = KUR.split(baslik)[1].split("\n---")[0]
    rows = {int(m.group(1)): (m.group(2).replace("**", ""), m.group(3)) for m in re.finditer(r"^\| (\d+) \| (.+?) \| (.+?) \|$", b, re.M)}
    baskan = re.search(r"\*\*Kurul Başkanı:\*\* (.+)", b).group(1)
    return rows, baskan


KURUL, BASKAN = tablo("## 1. Hâkim / Savcı kurulu" if tip == "hakim" else "## 2. Avukat kurulu")
CIFT = {"hizli": [(1, 2), (5, 6)], "dengeli": {"hakim": [(1, 2), (3, 4), (5, 6)], "avukat": [(1, 2), (5, 6), (7, 8)]}[tip]}[kademe] \
    if kademe == "hizli" else {"hakim": [(1, 2), (3, 4), (5, 6)], "avukat": [(1, 2), (5, 6), (7, 8)]}[tip]
UYELER = []
for a, b in CIFT:
    UYELER += [(a, b), (b, a)]
YORUMCU = [1, 3, 11, 13, 14, 15] if kademe == "hizli" else [1, 3, 6, 7, 11, 12, 13, 14, 15, 16, 18, 19]
KOR = {11, 13, 15} if kademe == "hizli" else {11, 13, 15, 19}
yb_b = KUR.split("## 19 Bağımsız Yorumcu")[1]
PROF = {}
for m in re.finditer(r"^\| (\d+) \| (.+?) \|(?: (.+?) \|)?$", yb_b, re.M):
    PROF[int(m.group(1))] = m.group(2).replace("**", "") + ((" — denetim açısı: " + m.group(3)) if m.group(3) else "")

KD = f"{D}/kaynak-dosyasi.md"
KARAR = f"{D}/karar-tur{tur}.md"
ARAS = ["Mevzuat araştırmacısı", "İçtihat araştırmacısı", "Tuzak ve güncellik araştırmacısı"]
GOREV = {}
for m in re.finditer(r"^\| \*\*(\d)\. (.+?)\*\* \| (.+?) \|$", SK, re.M):
    GOREV[m.group(2)] = m.group(3)

if adim == "arastirma":
    base = blok("Sen Hukuk Kurulu'nun Araştırma Masası", 0) if False else None
    i = SK.index("```\nSen Hukuk Kurulu'nun Araştırma Masası")
    base = SK[i + 4:SK.index("\n```", i + 4)]
    masalar = ["A", "B"] if kademe == "dengeli" else [""]
    for masa in masalar:
        for n, ad in enumerate(ARAS, 1):
            t = base.replace("[Çerçeve Metni]", "ÇERÇEVE METNİ:\n" + cer).replace("[araştırmacı adı]", ad).replace("[yukarıdaki tablodan görev]", GOREV[ad])
            if masa:
                t = t.replace("[A/B]", masa)
            else:
                t = re.sub(r"Sen Hukuk Kurulu'nun Araştırma Masası \[A/B\]'de .*?'sın\. Başka bir masa da aynı konuyu senden habersiz araştırıyor; onu görmüyorsun\.",
                           f"Sen Hukuk Kurulu'nun Araştırma Masası'nda {ad}'sın. Diğer iki araştırmacı senden habersiz çalışıyor.", t)
            yaz(f"istem-arastirma-{masa}{n}.md", net(t))

elif adim == "birlestir":
    if kademe == "dengeli":
        kural = SK[SK.index("Altı sonucu tek bir **Kaynak Dosyası**"):SK.index("İlerleme satırı: \"⚖️ Araştırma Masası")]
    else:
        kural = SK[SK.index("Üç sonucu tek bir **Kaynak Dosyası**"):SK.index("İlerleme satırı: \"⚖️ Araştırma Masası")]
    t = ("Sen Hukuk Kurulu'nun Yazı İşleri Müdürü yardımcısısın. Görevin yalnızca araştırmacıların bulgularını aşağıdaki kurallara göre tek bir Kaynak Dosyası'nda birleştirmek. "
         "Kendi bilgini, görüşünü ya da çıkarımını EKLEME; araştırma yapma; hiçbir bulguyu doğru/yanlış diye düzeltme. Yalnızca araştırmacıların yazdıklarını düzenle.\n\nBİRLEŞTİRME KURALLARI:\n" + kural +
         "\n\nÇERÇEVE METNİ:\n" + cer + "\n\nARAŞTIRMACI ÇIKTILARI (tam metin):\n")
    for p in sorted(glob.glob(f"{D}/arastirma-*.md")):
        t += f"\n--- {os.path.basename(p)} ---\n" + oku(p) + "\n"
    yaz("istem-birlestir.md", t)

elif adim == "uye":
    base = blok("### 1. adım")
    for no, (u, es) in enumerate(UYELER, 1):
        t = base.replace("[Üye No]", str(no)).replace("[Unvan/Profil]", KURUL[u][0]).replace("[kurullar.md'deki tanım]", KURUL[u][1]).replace("[eşin unvanı]", KURUL[es][0])
        t = t.replace("[Çerçeve Metni]", "ÇERÇEVE METNİ:\n" + cer).replace("[Kaynak Dosyası]", oku(KD))
        yaz(f"istem-uye-{no}.md", net(t))

elif adim == "tartisma":  # yalnız dengeli
    base = blok("### 2. adım: Kurul içi tartışma")
    for no, (u, es) in enumerate(UYELER, 1):
        esno = [i for i, (x, _) in enumerate(UYELER, 1) if x == es][0]
        t = f"Sen Hukuk Kurulu'nun {no} numaralı üyesisin: {KURUL[u][0]}. Düşünce yapın: {KURUL[u][1]}\n\nÇERÇEVE METNİ:\n{cer}\n\nKAYNAK DOSYASI:\n{oku(KD)}\n\nSENİN İLK GÖRÜŞÜN:\n{oku(f'{D}/uye-{no}.md')}\n\n"
        t += base.replace("[unvan]", KURUL[es][0]) + "\n\nDİĞER ÜYELERİN GÖRÜŞLERİ (tam metin):\n"
        for k, (x, _) in enumerate(UYELER, 1):
            if k != no:
                t += f"\n--- Üye {k}: {KURUL[x][0]} ---\n" + oku(f"{D}/uye-{k}.md") + "\n"
        yaz(f"istem-tartisma-{no}.md", t)

elif adim == "karsitez":
    i = SK.index("```\nSen Hukuk Kurulu'nun Karşı Tez Raportörüsün")
    base = SK[i + 4:SK.index("\n```", i + 4)]
    gor = ""
    kaynak = "tartisma" if kademe == "dengeli" else "uye"
    for k, (x, _) in enumerate(UYELER, 1):
        gor += f"\n--- Üye {k}: {KURUL[x][0]} ---\n" + oku(f"{D}/{kaynak}-{k}.md") + "\n"
        if tur > 1:
            gor += f"\n[Tur {tur} itiraz cevabı]\n" + oku(f"{D}/itiraz-cevap-tur{tur}-{k}.md") + "\n"
    t = base.replace("[Çerçeve Metni]", "ÇERÇEVE METNİ:\n" + cer).replace("[Kaynak Dosyası]", "KAYNAK DOSYASI:\n" + oku(KD))
    t = re.sub(r"\[(2\. adımdaki SON GÖRÜŞ'ler|1\. adımdaki 4 görüş)\]", "KURUL ÜYELERİNİN GÖRÜŞLERİ (tam metin):\n" + gor.replace("\\", "\\\\"), t)
    yaz(f"istem-karsitez-tur{tur}.md", net(t))

elif adim == "baskan":
    i = SK.index("```\nSen Hukuk Kurulu Başkanı'sın")
    base = SK[i + 4:SK.index("\n```", i + 4)]
    t = ""
    if kademe == "hizli":
        t += "Üyeler birbirinin görüşünü görmedi. Zıt eşlerin görüşlerini birbirine karşı sen tart.\n"
    t += base.replace("[profil]", BASKAN)
    if tip == "hakim":
        i = SK.index("**Yargı mensubu (hâkim/savcı) için Başkan'ın istemine şu da eklenir:**")
        j = SK.index("```\n", i) + 4
        t += "\n\n" + SK[j:SK.index("\n```", j)]
    t += "\n\nÇERÇEVE METNİ:\n" + cer + "\n\nKAYNAK DOSYASI:\n" + oku(KD) + "\n\nKURUL ÜYELERİNİN GÖRÜŞLERİ (tam metin):\n"
    for k, (x, _) in enumerate(UYELER, 1):
        t += f"\n--- Üye {k}: {KURUL[x][0]} — ilk görüş ---\n" + oku(f"{D}/uye-{k}.md") + "\n"
        if kademe == "dengeli":
            t += f"\n--- Üye {k} — tartışma cevabı ---\n" + oku(f"{D}/tartisma-{k}.md") + "\n"
    t += f"\nKARŞI TEZ RAPORTÖRÜ:\n" + oku(f"{D}/karsitez-tur1.md") + "\n"
    for tt in range(2, tur + 1):
        t += f"\n=== TUR {tt-1} NİHAİ KARARI ===\n" + oku(f"{D}/karar-tur{tt-1}.md")
        t += f"\n=== TUR {tt-1} YORUMCULAR BAŞKANI ===\n" + oku(f"{D}/yb-tur{tt-1}.md")
        for k in range(1, len(UYELER) + 1):
            t += f"\n--- Üye {k} itiraz cevabı (tur {tt}) ---\n" + oku(f"{D}/itiraz-cevap-tur{tt}-{k}.md") + "\n"
        t += f"\nKARŞI TEZ (tur {tt}):\n" + oku(f"{D}/karsitez-tur{tt}.md") + "\n"
    t = t.replace("NİHAİ KARAR (TUR [n])", f"NİHAİ KARAR (TUR {tur})")
    yaz(f"istem-baskan-tur{tur}.md", net(t))

elif adim == "yorumcu":
    UZ = blok("Uzman Yorumcu istemi:")
    DE = blok("Kaynak Denetçisi istemi:")
    i = SK.index("```\nSana bilerek Kaynak Dosyası verilmedi")
    KORB = SK[i + 4:SK.index("\n```", i + 4)].split("\n[İNTERNET")[0]
    onceki = ""
    if tur > 1:
        onceki = "ÖNCEKİ TURDAKİ İTİRAZLAR VE KURULUN CEVAPLARI:\n" + oku(f"{D}/yb-tur{tur-1}.md") + "\n\nKURUL BAŞKANI'NIN İTİRAZLARA CEVABI yeni kararın içindedir. Karşılanan itirazlar için yeniden itiraz etme; yeni itiraz ancak karar değiştiği için doğduysa geçerlidir."
    for n in YORUMCU:
        t = (UZ if n <= 10 else DE).replace("[profil]", PROF[n])
        t = t.replace("[Çerçeve Metni]", "ÇERÇEVE METNİ:\n" + cer).replace("[Nihai Karar]", "NİHAİ KARAR:\n" + oku(KARAR))
        t = re.sub(r"\[Tur 2\+ ise:[^\]]*\]", onceki, t)
        if n in KOR:
            t = t.replace("[Kaynak Dosyası]\n", "") + "\n\n" + KORB
            t = net(t, "en fazla 6 arama; amaç: tavsiye adımlarını ve kararın dayandığı her bilgiyi kendi aramanla sınamak")
        else:
            t = net(t.replace("[Kaynak Dosyası]", "KAYNAK DOSYASI:\n" + oku(KD)))
        yaz(f"istem-yorumcu-tur{tur}-{n:02d}.md", t)

elif adim == "yb":
    i = SK.index("**B. Yorumcular Başkanı")
    j = SK.index("```\n", i) + 4
    t = net(SK[j:SK.index("\n```", j)])
    t += "\n\nÇERÇEVE METNİ:\n" + cer + "\n\nKAYNAK DOSYASI (kör denetçilere verilmedi):\n" + oku(KD) + "\n\nNİHAİ KARAR:\n" + oku(KARAR)
    if tur > 1:
        t += "\n\nÖNCEKİ TURUN SON YORUMU:\n" + oku(f"{D}/yb-tur{tur-1}.md")
    t += "\n\nYORUMLAR (tam metin):\n"
    for n in YORUMCU:
        g = "Uzman Yorumcu" if n <= 10 else ("KÖR Kaynak Denetçisi" if n in KOR else "Kaynak Denetçisi")
        t += f"\n--- Yorumcu {n} ({g}) ---\n" + oku(f"{D}/yorumcu-tur{tur}-{n:02d}.md") + "\n"
    yaz(f"istem-yb-tur{tur}.md", t)

elif adim == "itiraz":  # UYUMSUZ: üyeler itirazlara cevap verir (tur = yeni tur)
    for no, (u, es) in enumerate(UYELER, 1):
        t = (f"Sen Hukuk Kurulu'nun {no} numaralı üyesisin: {KURUL[u][0]}. Düşünce yapın: {KURUL[u][1]}\n\n"
             f"Bağımsız yorumcular kurulun Nihai Kararı'na itiraz etti. İtirazlara cevap ver: her itiraz için kabul / ret + neden + kaynak. En fazla 200 kelime. Sonunda SON GÖRÜŞÜM: [tek cümle].\n\n"
             f"ÇERÇEVE METNİ:\n{cer}\n\nKAYNAK DOSYASI:\n{oku(KD)}\n\nSENİN İLK GÖRÜŞÜN:\n{oku(f'{D}/uye-{no}.md')}\n\n"
             f"KURULUN TUR {tur-1} NİHAİ KARARI:\n{oku(f'{D}/karar-tur{tur-1}.md')}\n\nYORUMCULAR BAŞKANI'NIN SON YORUMU VE İTİRAZLAR:\n{oku(f'{D}/yb-tur{tur-1}.md')}\n\n"
             "[İNTERNET KURALLARI: en fazla 2 arama; amaç: yalnızca itirazların kaynağını doğrulamak]")
        if kademe == "dengeli" and tur > 1:
            pass
        yaz(f"istem-itiraz-tur{tur}-{no}.md", net(t))

elif adim == "sonkontrol":
    i = SK.index("### 6. adım: Son kontrol (ana ajan)")
    kural = SK[i:SK.index("**Doğrulama Turu:**", i)]
    t = ("Sen Hukuk Kurulu'nun son kontrol görevlisisin (skill'de bu adımı ana ajan yapar; bu testte yürütücü tarafsız kalsın diye sana verildi). "
         "Aşağıdaki kurallara göre kesinleşen Nihai Karar'daki her tavsiye adımını kontrol et. Kendi tavsiyeni yazma. "
         "Çıktın: (1) her tavsiye adımı için son güç etiketi ve alıntı doğrulaması sonucu, (2) yapılması gereken ayrıntı düzeltmeleri, (3) DOĞRULAMA TURU GEREKİR: Evet/Hayır + nedeni ve kaynağı.\n\n"
         + kural + "\n\nÇERÇEVE METNİ:\n" + cer + "\n\nKAYNAK DOSYASI:\n" + oku(KD) + "\n\nKESİNLEŞEN NİHAİ KARAR:\n" + oku(KARAR)
         + "\n\nSON YORUM:\n" + oku(f"{D}/yb-tur{tur}.md") + "\n\n[İNTERNET KURALLARI: en fazla 8 arama; amaç: kritik adımların dayanaklarını ve alıntılarını resmî kaynaktan doğrulamak]")
    yaz("istem-sonkontrol.md", net(t))

elif adim == "rapor":
    i = SK.index("### 7. adım: Rapor")
    kural = SK[i:SK.index("Sohbette yalnızca raporu göster", i)]
    t = (f"Sen Hukuk Kurulu'nun rapor yazarısın. Aşağıdaki kurallara ve şu şablon dosyasına göre raporu yaz: {REPO}/hukuk-kurulu-{kademe}/references/rapor-sablonu.md (bu dosyayı okuyabilirsin). "
         "Raporu yalnızca aşağıdaki süreç kayıtlarına dayandır; kendi hukuki bilgini, yeni tavsiye ya da yeni kaynak EKLEME. Son kontrolün düzeltmelerini uygula. Raporun sonuna 'Süreçten sapmalar' bölümüne şunu yaz: "
         "'Bu bir test çalıştırmasıdır; Kaynak Dosyası birleştirme, son kontrol ve rapor yazımı yürütücü yerine ayrı alt ajanlarca yapıldı.'\n\n" + kural
         + "\n\nÇERÇEVE METNİ:\n" + cer + "\n\nKAYNAK DOSYASI:\n" + oku(KD))
    for k, (x, _) in enumerate(UYELER, 1):
        t += f"\n\n--- Üye {k}: {KURUL[x][0]} ---\n" + oku(f"{D}/uye-{k}.md")
    for tt in range(1, tur + 1):
        t += f"\n\n=== KARŞI TEZ TUR {tt} ===\n" + oku(f"{D}/karsitez-tur{tt}.md")
        t += f"\n\n=== NİHAİ KARAR TUR {tt} ===\n" + oku(f"{D}/karar-tur{tt}.md")
        t += f"\n\n=== SON YORUM TUR {tt} ===\n" + oku(f"{D}/yb-tur{tt}.md")
    t += "\n\n=== SON KONTROL ===\n" + oku(f"{D}/sonkontrol.md")
    t += ("\n\nÇIKTI: İki dosya yaz: (1) rapor -> " + D + "/rapor-v3.md, (2) Süreç Dosyası -> " + D + "/rapor-v3-surec.md. "
          "Raporu yazdıktan sonra şablondaki 'Uzunluk denetimi' adımlarını uygula: kelime sayısını `wc -w " + D + "/rapor-v3.md` komutuyla ölç (yalnızca bu komutu çalıştırabilirsin), sınırı aşıyorsa şablondaki sırayla kısalt ve yeniden ölç.")
    yaz("istem-rapor.md", t)

print(run, adim, tur, "ok", sorted(os.path.basename(p) for p in glob.glob(f"{D}/istem-{adim}*")))
