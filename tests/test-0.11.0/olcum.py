"""0.11.0 koşularının maliyetini ve tokenlarını rol ve model bazında çıkarır (liste fiyatları, model bazlı).

T1/T2 (skill'i Claude Code yürütür): ~/.claude/projects/<koşu klasörü>/ altındaki oturum kayıtları okunur;
her API isteğinin usage alanı, isteğin kendi modelinin fiyatıyla çarpılır. Rol, alt ajan isteminin ilk satırından tanınır.
T3/T4 (kod yürütür): koşunun kayitlar/cagrilar.jsonl dosyasındaki her çağrının modelUsage değeri (SDK'nın verdiği,
devam çağrılarında farkı alınmış) kullanılır.

Kullanım: python3 -I olcum.py <koşu klasörü>...   → tablo yazar ve <koşu>/olcum.json kaydeder
"""
import glob, json, os, re, sys
from collections import defaultdict

# $/milyon token: giriş, 5 dk önbellek yazma, 1 sa önbellek yazma, önbellekten okuma, çıktı
FIYAT = {
    "opus": dict(input=4.0, w5=5.0, w1h=8.0, read=0.20, output=20.0),
    "sonnet": dict(input=2.0, w5=2.5, w1h=4.0, read=0.10, output=10.0),
    "haiku": dict(input=0.10, w5=0.125, w1h=0.20, read=0.01, output=0.50),
}
def aile(model):
    m = (model or "").lower()
    for a in ("opus", "sonnet", "haiku"):
        if a in m: return a
    return "opus"

ROLLER = [  # sıra önemli: başkanların istemi "kör denetçi" gibi başka rol adlarını da içerir
    ("Yorumcular Başkanı", r"tarafsız Yorumcular Başkanı"),
    ("Kurul Başkanı", r"Hukuk Kurulu Başkanı'sın|Hukuk Kurulu Başkanı"),
    ("Karşı Tez", r"Karşı Tez Raportörü"),
    ("Kör denetçi", r"Kör Kaynak Denetçisi|bilerek Kaynak Dosyası verilmedi|KÖR denetçi|Kör Denetçi|kör denetçi"),
    ("Kaynak denetçisi", r"bağımsız bir Kaynak Denetçisi|Kaynak Denetçisi \d|Sen Kaynak Denetçisi"),
    ("Araştırmacı", r"Araştırma Masası"),
    ("Uzman yorumcu", r"bağımsız bir hukuk yorumcusu|Uzman Yorumcu"),
    ("Kurul üyesi", r"numaralı üyesisin|Kurul Üyesi|kurul üyesi"),
]
def rol_bul(ilk):
    bas = ilk[:300]
    for ad, rx in ROLLER:
        if re.search(rx, bas): return ad
    return "Diğer"

def bos(): return defaultdict(float)

def ekle(t, model, u):
    """u: input, w5, w1h, read, output (token)"""
    a = aile(model); f = FIYAT[a]
    for k in ("input", "w5", "w1h", "read", "output"):
        t[k] += u.get(k, 0)
        t["usd"] += u.get(k, 0) * f[k] / 1e6
    t["usd_" + a] += sum(u.get(k, 0) * f[k] / 1e6 for k in ("input", "w5", "w1h", "read", "output"))
    t["thinking"] += u.get("thinking", 0)

def oturum_oku(yol, t):
    ilk, gor = None, set()
    for s in open(yol, encoding="utf-8"):
        try: o = json.loads(s)
        except Exception: continue
        m = o.get("message") or {}
        if ilk is None and o.get("type") == "user":
            c = m.get("content"); ilk = c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)
        if o.get("type") != "assistant" or m.get("id") in gor: continue
        gor.add(m.get("id"))
        u = m.get("usage") or {}
        cc = u.get("cache_creation") or {}
        w1h = cc.get("ephemeral_1h_input_tokens", 0)
        w5 = cc.get("ephemeral_5m_input_tokens", u.get("cache_creation_input_tokens", 0) - w1h)
        ekle(t, m.get("model"), dict(input=u.get("input_tokens", 0), w5=w5, w1h=w1h, read=u.get("cache_read_input_tokens", 0),
                                     output=u.get("output_tokens", 0), thinking=(u.get("output_tokens_details") or {}).get("thinking_tokens", 0)))
        t["istek"] += 1
        t.setdefault("modeller", set()).add(m.get("model"))
    return ilk or ""

def skill_kosusu(kosu):
    proje = os.path.expanduser("~/.claude/projects/") + re.sub(r"[^A-Za-z0-9]", "-", os.path.realpath(kosu))
    anaj = sorted(glob.glob(os.path.join(proje, "*.jsonl")), key=os.path.getmtime)
    sid = None
    try: sid = json.load(open(os.path.join(kosu, "sonuc.json"))).get("session_id")
    except Exception: pass
    if sid:  # aynı klasörde yarım kalmış eski koşular varsa yalnızca son koşunun oturumu sayılır
        anaj = [a for a in anaj if os.path.basename(a) == sid + ".jsonl"]
    elif anaj:  # sonuc.json'da oturum kimliği yoksa en son oturum
        anaj = anaj[-1:]; sid = os.path.basename(anaj[0])[:-6]
    roller = defaultdict(list)
    yur = bos()
    for a in anaj:
        oturum_oku(a, yur)
    for y in sorted(glob.glob(os.path.join(proje, sid or "*", "subagents", "*.jsonl"))):
        t = bos(); ilk = oturum_oku(y, t)
        kesik = '"error":"rate_limit"' in open(y, encoding="utf-8").read()
        roller[("Kesinti kaybı: " if kesik else "") + rol_bul(ilk)].append(t)
    roller["Yürütücü (ana ajan)"].append(yur)
    # WebFetch'in arka plandaki küçük model maliyeti oturum kayıtlarında yok; sonuc.json'daki modelUsage'tan eklenir
    ek = {}
    try:
        s = json.load(open(os.path.join(kosu, "sonuc.json")))
        for md, k in (s.get("modelUsage") or {}).items():
            if "haiku" in md: ek["WebFetch (Haiku)"] = k.get("costUSD", 0)
        ek["_resmi_toplam"] = s.get("total_cost_usd")
    except Exception: pass
    return roller, ek

KOD_ROL = [("Kör denetçi", "Kör denetçi"), ("Kaynak denetçisi", "Kaynak denetçisi"), ("Yorumcular Başkanı", "Yorumcular Başkanı"),
           ("Kurul Başkanı", "Kurul Başkanı"), ("Karşı Tez", "Karşı Tez"), ("Araştırmacı", "Araştırmacı"), ("Uzman yorumcu", "Uzman yorumcu"),
           ("Kurul üyesi", "Kurul üyesi"), ("karar-okuyucu", "Karar okuyucu"), ("Yazı İşleri", "Yürütücü işleri (kod + Opus)")]
def kod_kosusu(kosu):
    roller = defaultdict(list); ek = {}
    oturumlar = {}
    for s in open(os.path.join(kosu, "kayitlar", "cagrilar.jsonl"), encoding="utf-8"):
        c = json.loads(s)
        ad = next((v for k, v in KOD_ROL if c["rol"].startswith(k)), "Diğer")
        anahtar = (ad, c["session"])
        t = oturumlar.get(anahtar)
        if t is None:
            t = bos(); oturumlar[anahtar] = t; roller[ad].append(t)
        for md, k in (c.get("modelUsage") or {}).items():
            if "haiku" in md:
                ek["WebFetch (Haiku)"] = ek.get("WebFetch (Haiku)", 0) + k.get("costUSD", 0); continue
            w1h = k.get("cacheCreationEphemeral1hInputTokens", 0)
            w5 = k.get("cacheCreationInputTokens", 0) - w1h
            ekle(t, md, dict(input=k.get("inputTokens", 0), w5=w5, w1h=w1h, read=k.get("cacheReadInputTokens", 0), output=k.get("outputTokens", 0), thinking=k.get("thinkingTokens", 0)))
            t.setdefault("modeller", set()).add(md)
        t["istek"] += c.get("turlar", 0)
        ek["_resmi_toplam"] = ek.get("_resmi_toplam", 0) + c.get("usd", 0)
    return roller, ek

def rapor(kosu):
    kod = os.path.exists(os.path.join(kosu, "kayitlar", "cagrilar.jsonl"))
    roller, ek = kod_kosusu(kosu) if kod else skill_kosusu(kosu)
    satirlar = []; genel = bos()
    for r, L in sorted(roller.items(), key=lambda kv: -sum(x["usd"] for x in kv[1])):
        top = bos()
        for x in L:
            for k, v in x.items():
                if k != "modeller": top[k] += v
        mod = sorted({aile(m) for x in L for m in x.get("modeller", set()) if m})
        satirlar.append(dict(rol=r, n=len(L), model="+".join(mod), **{k: round(v, 4) for k, v in top.items()}))
        for k, v in top.items(): genel[k] += v
    haiku = ek.get("WebFetch (Haiku)", 0)
    kayip = sum(x["usd"] for r in satirlar if r["rol"].startswith("Kesinti kaybı") for x in [r])
    sonuc = dict(kosu=os.path.basename(kosu), yontem="kod" if kod else "skill", roller=satirlar, kesinti_kaybi_usd=round(kayip, 2),
                 kesintisiz_usd=round(genel["usd"] + haiku - kayip, 2),
                 toplam_usd=round(genel["usd"] + haiku, 2), haiku_usd=round(haiku, 2), resmi_toplam=ek.get("_resmi_toplam"),
                 token=dict(input=int(genel["input"]), onbellege_yazma=int(genel["w5"] + genel["w1h"]), onbellekten_okuma=int(genel["read"]),
                            cikti=int(genel["output"]), dusunme=int(genel["thinking"])),
                 usd_model=dict(opus=round(genel["usd_opus"], 2), sonnet=round(genel["usd_sonnet"], 2), haiku=round(genel["usd_haiku"] + haiku, 2)))
    json.dump(sonuc, open(os.path.join(kosu, "olcum.json"), "w"), ensure_ascii=False, indent=1)
    print(f"\n### {sonuc['kosu']} ({sonuc['yontem']})  toplam {sonuc['toplam_usd']} $  (oturumun kendi toplamı: {sonuc['resmi_toplam']}; kesinti kaybı {sonuc['kesinti_kaybi_usd']} $ → kesintisiz {sonuc['kesintisiz_usd']} $)")
    print(f"{'Rol':28}{'n':>3} {'model':13}{'istek':>6}{'yazma':>11}{'okuma':>12}{'çıktı':>9}{'$':>8}")
    for s in satirlar:
        print(f"{s['rol'][:28]:28}{s['n']:>3} {s['model'][:13]:13}{int(s.get('istek',0)):>6}{int(s.get('w5',0)+s.get('w1h',0)):>11}{int(s.get('read',0)):>12}{int(s.get('output',0)):>9}{s['usd']:>8.2f}")
    print("token:", sonuc["token"], "| $ model:", sonuc["usd_model"])
    return sonuc

if __name__ == "__main__":
    for k in sys.argv[1:]: rapor(k)
