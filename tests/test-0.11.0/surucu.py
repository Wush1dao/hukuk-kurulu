"""Gece koşularını yürütür. Her koşu depo dışındaki ayrı bir klasörde, anahtardan habersiz çalışır.
Kullanım limiti dolarsa koşu baştan başlamaz: limit yenilenene kadar beklenir, sonra
- T1/T2 (claude -p): aynı oturum --resume ile kaldığı yerden sürdürülür;
- T3/T4 (kod): kod yürütücüsü biten çağrıları kayitlar/biten/ altından yeniden kullanır (zaten kendi içinde de bekler).
Her parça sonucu sonuc-<n>.json olarak saklanır; sonuc.json son parçadır.
Kullanım: python3 -I surucu.py <eşzamanlılık> <koşu kimliği>...   (kimlik: T1-Q5, T2-Q4, T3-Q2 ...)"""
import datetime as dt, json, os, re, shutil, subprocess, sys, time, threading
from concurrent.futures import ThreadPoolExecutor

TEST = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.expanduser("~/hk-gece-0.11")
GUNLUK = os.path.join(TEST, "surucu-gunluk.txt")
kilit = threading.Lock()
LIMIT = re.compile(r"usage limit|limit reached|hit your .{0,20}limit|rate.?limit|resets (at )?\d|out of extra usage", re.I)

def yaz(s):
    with kilit:
        with open(GUNLUK, "a") as f: f.write(f"{dt.datetime.now():%H:%M:%S} {s}\n")

def hazirla(kimlik):
    t, q = kimlik.split("-")
    d = os.path.join(KOK, kimlik)
    girdi = open(os.path.join(TEST, "girdiler", q + ".md"), encoding="utf-8").read()
    if not os.path.exists(d):
        os.makedirs(d)
        if t in ("T1", "T2"):
            ad = "hukuk-kurulu-" + t.lower()
            shutil.copytree(os.path.join(TEST, "skill", ad), os.path.join(d, ".claude", "skills", ad))
            open(os.path.join(d, "istem.md"), "w", encoding="utf-8").write(f"/{ad} Aşağıdaki soruyu kurula sun.\n{girdi}")
        else:
            open(os.path.join(d, "girdi.md"), "w", encoding="utf-8").write(girdi)
    return d, t

def sonuc_oku(d):
    try: return json.load(open(os.path.join(d, "sonuc.json")))
    except Exception: return {}

def limit_mesaji(d, s):
    metin = json.dumps(s, ensure_ascii=False)
    e = os.path.join(d, "stderr.txt")
    if os.path.exists(e): metin += open(e, errors="ignore").read()[-3000:]
    return metin if LIMIT.search(metin) else None

def bekle(mesaj):
    simdi = dt.datetime.now()
    hedef = simdi + dt.timedelta(minutes=30)
    m = re.search(r"resets (\d{1,2})(?::(\d{2}))?\s*(am|pm)", mesaj or "", re.I)
    if m:
        saat = int(m.group(1)) % 12 + (12 if m.group(3).lower() == "pm" else 0)
        h = simdi.replace(hour=saat, minute=int(m.group(2) or 0), second=0) + dt.timedelta(minutes=2)
        if h <= simdi: h += dt.timedelta(days=1)
        hedef = h
    yaz(f"limit: {hedef:%H:%M}'e kadar bekleniyor")
    time.sleep(max(0, (hedef - simdi).total_seconds()))

def kos(kimlik, devam_sid=None):
    d, t = hazirla(kimlik)
    ortam = dict(os.environ, HK_TEST=TEST, ANTHROPIC_DEFAULT_SONNET_MODEL="claude-sonnet-5-5", ANTHROPIC_DEFAULT_OPUS_MODEL="claude-opus-5-5")
    ortam.pop("ANTHROPIC_API_KEY", None)
    sid = devam_sid
    for parca in range(1, 9):
        if t in ("T1", "T2"):
            komut = [os.path.join(TEST, "kos.sh"), d, "hukuk-kurulu-" + t.lower()] + ([sid] if sid else [])
        else:
            komut = ["node", os.path.join(TEST, "kod", "kurul.mjs"), "--test", t, "--klasor", d]
        yaz(f"{kimlik} başladı (parça {parca}{', devam ' + sid[:8] if sid else ''})")
        bas = time.time()
        if t in ("T1", "T2"):
            subprocess.run(komut, env=ortam, cwd=d)
        else:
            with open(os.path.join(d, "stdout.txt"), "a") as o, open(os.path.join(d, "stderr.txt"), "a") as e:
                subprocess.run(komut, env=ortam, cwd=d, stdout=o, stderr=e)
        s = sonuc_oku(d)
        if s: shutil.copy(os.path.join(d, "sonuc.json"), os.path.join(d, f"sonuc-{parca}.json"))
        lim = limit_mesaji(d, s) if (not s or s.get("is_error") or LIMIT.search(str(s.get("result", ""))[:300])) else None
        yaz(f"{kimlik} parça {parca} bitti: {round((time.time()-bas)/60)} dk, maliyet {s.get('total_cost_usd')}, limit {bool(lim)}")
        if lim:
            if t in ("T1", "T2"): sid = s.get("session_id") or sid
            # stderr'deki eski limit satırı bir sonraki parçayı yanıltmasın
            os.rename(os.path.join(d, "stderr.txt"), os.path.join(d, f"stderr-{parca}.txt"))
            bekle(lim); continue
        if not s and parca < 3:
            yaz(f"{kimlik}: sonuç yok (çökme), yeniden"); continue
        yaz(f"{kimlik} TAMAM"); return
    yaz(f"{kimlik} 8 parçada bitmedi")

if __name__ == "__main__":
    n = int(sys.argv[1]); isler = sys.argv[2:]
    os.makedirs(KOK, exist_ok=True)
    yaz(f"sürücü başladı: {isler}")
    def calis(x):
        kimlik, _, sid = x.partition(":")
        try: kos(kimlik, sid or None)
        except Exception as e: yaz(f"{kimlik} HATA: {e}")
    with ThreadPoolExecutor(n) as ex:
        list(ex.map(calis, isler))
    yaz("sürücü bitti")
