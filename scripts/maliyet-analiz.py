"""Bir Hukuk Kurulu koşusunun maliyetini rol bazında çıkarır (Opus 5.5 liste fiyatları).

Claude Code her oturumun kaydını ~/.claude/projects/<klasör>/<oturum>.jsonl dosyasına,
alt ajanlarınkini <oturum>/subagents/ klasörüne yazar. Betik her API isteğinin usage
alanını okur ve rolü alt ajan isteminin ilk satırından tanır.

Kullanım: python3 -I scripts/maliyet-analiz.py <ana oturum .jsonl> <subagents klasörü>
Sınır: WebFetch'in arka planda kullandığı küçük modelin (Haiku) maliyeti bu kayıtlarda
yoktur; onu oturum sonundaki total_cost_usd / modelUsage değerinden alın.
"""
import glob
import json
import os
import re
import sys
from collections import defaultdict

# $/milyon token (Opus 5.5): giriş, 5 dk önbellek yazma, 1 sa önbellek yazma, önbellek okuma, çıktı
FIYAT = dict(input=4.0, w5=5.0, w1h=8.0, read=0.20, output=20.0)

ROLLER = [
    ("Kör denetçi", r"Kör Kaynak Denetçisi|bilerek Kaynak Dosyası verilmedi|KÖR denetçi|Kör Denetçi [0-9]"),
    ("Kaynak denetçisi", r"bağımsız bir Kaynak Denetçisi|Sen Kaynak Denetçisi"),
    ("Yorumcular Başkanı", r"tarafsız Yorumcular Başkanı"),
    ("Kurul Başkanı", r"Hukuk Kurulu Başkanı"),
    ("Karşı Tez", r"Karşı Tez Raportörü"),
    ("Araştırmacı", r"Araştırma Masası"),
    ("Uzman yorumcu", r"bağımsız bir hukuk yorumcusu|Sen Uzman Yorumcu"),
    ("Kurul üyesi", r"numaralı üyesisin|Kurul Üyesi"),
]


def rol(ilk):
    bas = ilk[:200]
    for ad, rx in ROLLER:
        if re.search(rx, bas):
            return ad
    return "Diğer: " + bas[:60].replace("\n", " ")


def oku(yol):
    ilk, gor, t = None, set(), defaultdict(float)
    araclar = defaultdict(int)
    for satir in open(yol, encoding="utf-8"):
        try:
            o = json.loads(satir)
        except Exception:
            continue
        m = o.get("message") or {}
        if ilk is None and o.get("type") == "user":
            c = m.get("content")
            ilk = c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)
        if o.get("type") != "assistant":
            continue
        for b in m.get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use":
                araclar[b.get("name")] += 1
        if m.get("id") in gor:
            continue
        gor.add(m.get("id"))
        u = m.get("usage") or {}
        cc = u.get("cache_creation") or {}
        w1h = cc.get("ephemeral_1h_input_tokens", 0)
        w5 = cc.get("ephemeral_5m_input_tokens", u.get("cache_creation_input_tokens", 0) - w1h)
        t["istek"] += 1
        t["input"] += u.get("input_tokens", 0)
        t["w5"] += w5
        t["w1h"] += w1h
        t["read"] += u.get("cache_read_input_tokens", 0)
        t["output"] += u.get("output_tokens", 0)
        t["thinking"] += (u.get("output_tokens_details") or {}).get("thinking_tokens", 0)
        if t["istek"] == 1:
            t["ilk_okuma"] = u.get("cache_read_input_tokens", 0)
            t["ilk_yazma"] = u.get("cache_creation_input_tokens", 0)
    for k in ("input", "w5", "w1h", "read", "output"):
        t["usd_" + k] = t[k] * FIYAT[k] / 1e6
    t["usd"] = sum(t["usd_" + k] for k in ("input", "w5", "w1h", "read", "output"))
    return ilk or "", t, araclar


def main():
    ana, klasor = sys.argv[1], sys.argv[2]
    _, A, _ = oku(ana)
    roller = defaultdict(list)
    for y in sorted(glob.glob(os.path.join(klasor, "*.jsonl"))):
        ilk, t, ar = oku(y)
        t["araclar"] = dict(ar)
        roller[rol(ilk)].append(t)
    print(f"{'Rol':20}{'n':>3}{'istek/aj':>9}{'yazma/aj':>10}{'okuma/aj':>10}{'çıktı/aj':>9}{'düşünme%':>9}{'$/aj':>7}{'$ top':>8}")
    genel = 0.0
    for r, L in sorted(roller.items(), key=lambda kv: -sum(x["usd"] for x in kv[1])):
        n = len(L)
        s = lambda k: sum(x[k] for x in L)
        usd = s("usd")
        genel += usd
        th = s("thinking") / s("output") * 100 if s("output") else 0
        print(f"{r[:20]:20}{n:>3}{s('istek')/n:>9.1f}{(s('w5')+s('w1h'))/n:>10.0f}{s('read')/n:>10.0f}{s('output')/n:>9.0f}{th:>9.0f}{usd/n:>7.2f}{usd:>8.2f}")
        ar = defaultdict(int)
        for x in L:
            for k, v in x["araclar"].items():
                ar[k] += v
        print("    araç/aj:", {k: round(v / n, 1) for k, v in sorted(ar.items(), key=lambda kv: -kv[1])},
              "| ilk istek okuma/yazma medyan:",
              sorted(x["ilk_okuma"] for x in L)[n // 2], "/", sorted(x["ilk_yazma"] for x in L)[n // 2])
    print(f"\nAlt ajanlar toplam: ${genel:.2f}")
    print(f"Yürütücü (ana ajan): ${A['usd']:.2f}  [istek {A['istek']:.0f}, yazma {A['w5']+A['w1h']:.0f}, okuma {A['read']:.0f}, çıktı {A['output']:.0f}]")
    print(f"  kalemler: yazma ${A['usd_w5']+A['usd_w1h']:.2f}, okuma ${A['usd_read']:.2f}, çıktı ${A['usd_output']:.2f}")
    print(f"GENEL: ${genel + A['usd']:.2f}")
    alt = defaultdict(float)
    for L in roller.values():
        for x in L:
            for k in ("usd_w5", "usd_w1h", "usd_read", "usd_output", "usd_input"):
                alt[k] += x[k]
    print("Alt ajan kalemleri:", {k: round(v, 2) for k, v in alt.items()})


main()
