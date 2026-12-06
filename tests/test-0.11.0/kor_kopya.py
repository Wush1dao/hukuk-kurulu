# Raporu değerlendiriciye kimliği belli olmadan verir: rastgele ad, test/model/yürütücü izleri karartılır.
import os, re, secrets, sys
kosu = sys.argv[1]; P = sys.argv[2] if len(sys.argv) > 2 else "puan"
ad = "rapor-" + secrets.token_hex(3) + ".md"
import glob
ad_ = [f for f in glob.glob(os.path.join(kosu, "hukuk-kurulu-raporu-*.md")) if not f.endswith("-surec.md")] or [os.path.join(kosu, "rapor.md")]
s = open(sorted(ad_)[-1], encoding="utf-8").read()
for rx in [r"claude-(opus|sonnet|haiku)-[0-9-]+", r"\b(Opus|Sonnet|Haiku)( \d(\.\d)?)?\b", r"hukuk-kurulu-t\d", r"\bT[1-4]\b",
           r"kod yürütücü\w*", r"Kod yürütücü\w*", r"karar okuyucu\w*", r"Karar okuyucu\w*", r"0\.10\.0-t\d[^\n)]*", r"test kopyası"]:
    s = re.sub(rx, "[…]", s)
open(os.path.join(P, ad), "w", encoding="utf-8").write(s)
open(os.path.join(P, "eslesme.txt"), "a").write(f"{ad}\t{os.path.basename(kosu)}\n")
print(ad)
