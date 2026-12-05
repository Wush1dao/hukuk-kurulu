"""Hukuk Kurulu raporunun kelimelerini şablondaki tanıma göre sayar.

Kelime: boşlukla ayrılan ve içinde en az bir harf ya da rakam bulunan parça.
Markdown işaretleri (| - # * > ---, tablo ayraç satırları, liste numaraları
"1." gibi tek başına duran işaretler) ve tek başına duran güç etiketleri
(✅ 🟡 ⚠️ ⚔️ 🔎) kelime sayılmaz. `wc -w` bunları da saydığı için aynı raporda
yaklaşık yüzde 15-20 daha yüksek çıkar.

Bu betik yalnızca okur: dosyayı açar, sayar, sonucu yazar. Ağa çıkmaz,
dosya yazmaz.

Kullanım:
    python3 -I kelime-say.py RAPOR.md
    python3 -I kelime-say.py RAPOR.md --kademe hizli --profil vatandas

Sınır verildiyse ve rapor sınırı aşıyorsa çıkış kodu 1'dir.
"""
import argparse
import re
import sys

SINIRLAR = {
    "dengeli": {"vatandas": 750, "avukat": 1200, "hakim": 1500, "akademisyen": 2000},
    "hizli": {"vatandas": 600, "avukat": 1000, "hakim": 1200, "akademisyen": 1500},
}
BOLUM_SINIRLARI = {"özet": 200, "ek: kurul süreci": 120}
HARF_RAKAM = re.compile(r"\w", re.UNICODE)
AYRAC_SATIRI = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")


def say(satir: str) -> int:
    if AYRAC_SATIRI.match(satir):
        return 0
    return sum(1 for parca in satir.split() if HARF_RAKAM.search(parca))


def bolumler(metin: str):
    ad, toplam = "(başlık öncesi)", 0
    for satir in metin.splitlines():
        if satir.lstrip().startswith("#"):
            if toplam or ad != "(başlık öncesi)":
                yield ad, toplam
            ad, toplam = satir.lstrip("# ").strip(), 0
        toplam += say(satir)
    yield ad, toplam


def bolum_siniri(ad: str):
    kucuk = ad.lower()
    for anahtar, sinir in BOLUM_SINIRLARI.items():
        if anahtar in kucuk:
            return sinir
    return None


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("rapor")
    p.add_argument("--kademe", choices=sorted(SINIRLAR))
    p.add_argument("--profil", choices=sorted(SINIRLAR["hizli"]))
    a = p.parse_args()
    if bool(a.kademe) != bool(a.profil):
        p.error("--kademe ve --profil birlikte verilir")

    with open(a.rapor, encoding="utf-8") as f:
        metin = f.read()
    toplam, asan = 0, []
    for ad, n in bolumler(metin):
        toplam += n
        sinir = bolum_siniri(ad) if a.kademe else None
        isaret = ""
        if sinir and n > sinir:
            isaret = f"  ← bölüm sınırı {sinir}"
            asan.append(ad)
        print(f"{n:>6}  {ad}{isaret}")
    print(f"{toplam:>6}  TOPLAM")

    if not a.kademe:
        return 0
    sinir = SINIRLAR[a.kademe][a.profil]
    durum = "SINIR İÇİNDE" if toplam <= sinir else "SINIRI AŞIYOR"
    print(f"Sınır ({a.kademe}, {a.profil}): {toplam} / {sinir} kelime: {durum}")
    if asan:
        print("Bölüm sınırını aşan: " + ", ".join(asan))
    return 0 if toplam <= sinir and not asan else 1


if __name__ == "__main__":
    sys.exit(main())
