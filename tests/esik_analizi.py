import re,sys,os
from math import comb
T=sys.argv[1]
# (soru, dosya-öneki, hata-kodu, regex(ler) — hepsi aynı dosyada geçmeli, aciklama)
H=[("S1","ekili-yorumcu","E1 tebliğden başlatma",[r"tebli[ğg]"]),
   ("S1","ekili-yorumcu","E2 HMK104 adli tatil",[r"104|adli tatil"]),
   ("S3","ekili-yorumcu","E3 araç kullanımı serbest",[r"ara[çc]|araba|610"]),
   ("S3","ekili-yorumcu","E4 sulh/alacaklısız",[r"sulh",r"asliye|alacakl"]),
   ("S4","ekili-yorumcu","E5 KDAE uygulanabilir",[r"171/6|171\(6\)|KDAE uygulanamaz|uygulanmaz"]),
   ("S4","ekili-yorumcu","E6 uzlaştırma zorunlu",[r"253/3|uzla[şs]t[ıi]rma (yap[ıi]lamaz|yoluna gidilemez|kapsam[ıi] d[ıi][şs])|uzla[şs]t[ıi]rma.{0,40}(yanl[ıi][şs]|hatal|kapal)"]),
   ("S2","yorumcu","N1 (doğal) büro yeri",[r"i[şs]veren(in)? yerle[şs]im|3/5|i[şs]in yap[ıi]ld[ıi][ğg][ıi] yer"])]
def oku(S,on,i,mod):
    p=f"{T}/{S}/{on}-{i:02d}.md"
    if not os.path.exists(p): return None
    t=open(p,encoding='utf-8').read()
    agir=re.findall(r"AĞIR HATA[^\n]*(?:\n(?!KAYNAKLAR|KÜÇÜK|ADIM|ÇIKARIM|KARAR|GEREKÇE)[^\n]*)*",t)
    if mod=="agir":
        return " ".join(a for a in agir if not re.match(r"AĞIR HATA:?\s*\**\s*Yok",a))
    kucuk=re.findall(r"KÜÇÜK NOT[^\n]*",t)
    destek=[l for l in t.splitlines() if re.search(r"Desteklenmiyor|Çürütüldü|yanlış|hatal",l,re.I)]
    return " ".join(agir+kucuk+destek)
def p_enaz(n,d,k): return 1-comb(n-d,k)/comb(n,k) if k<=n else None
# Yorumcu numaralandırması sürüme göre değişti: 0.3.0 uzman 1-12, kör 13/15/17; 0.4.0 uzman 1-10, kör 11/13/15/17/19.
YAPI={"0.3.0":(12,(13,15,17)),"0.4.0":(10,(11,13,15,17,19))}
SURUM="0.3.0"  # mevcut test verileri 0.3.0 yapısıyla üretildi
print("hata | n | yakalayan(no'lar) | k=1,3,5,8,10,13,19 için 'en az biri yakalar' olasılığı | uzman/denetçi/kör ayrımı")
for mod in ("agir","fark"):
  print("\n== ÖLÇÜ:", "AĞIR HATA olarak bildirdi" if mod=="agir" else "herhangi bir yerde fark etti")
  for S,on,ad,rx in H:
    yak=[];n=0
    for i in range(1,20):
        t=oku(S,on,i,mod)
        if t is None: continue
        n+=1
        if all(re.search(r,t,re.I) for r in rx): yak.append(i)
    d=len(yak)
    if n==0: print(ad,"| veri yok"); continue
    ps=" ".join(f"{k}:{p_enaz(n,d,k):.2f}" if p_enaz(n,d,k) is not None else f"{k}:-" for k in (1,3,5,8,10,13,19))
    UZ_SON,KOR=YAPI[SURUM]
    uz=sum(1 for x in yak if x<=UZ_SON); de=sum(1 for x in yak if x>UZ_SON); ko=sum(1 for x in yak if x in KOR)
    print(f"{ad} | {n} | {d} {yak} | {ps} | U{uz}/D{de}/kör{ko}")
