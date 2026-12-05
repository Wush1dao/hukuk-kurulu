"""Üç kademenin ortak bölümlerini tam kuruldan (hukuk-kurulu/) kopyalar.

Tek doğru kaynak tam kuruldur. Temel kurallar, İnternet Kuralları,
references/ ve scripts/ dosyaları oradan Dengeli ve Hızlı kademelere aktarılır (rapor şablonundaki tur, üye ve yorumcu sayıları kademeye göre dönüştürülür); böylece
doğruluk kuralları kademeler arasında birbirinden ayrışmaz.

Kullanım:
    python3 -I scripts/kademeleri-esitle.py           # kopyala
    python3 -I scripts/kademeleri-esitle.py --kontrol # yalnızca kontrol et (fark varsa çıkış kodu 1)
"""
import pathlib
import re
import sys

KOK = pathlib.Path(__file__).resolve().parent.parent
TAM = KOK / "hukuk-kurulu"

# Kademeye göre değişen tek şey tur sınırıdır.
KADEMELER = {
    "hukuk-kurulu-dengeli": {"en fazla 5 tur": "en fazla 3 tur", "5 turda": "3 turda"},
    "hukuk-kurulu-hizli": {"en fazla 5 tur": "en fazla 2 tur", "5 turda": "2 turda"},
}
BLOKLAR = ["temel-kurallar", "internet-kurallari"]

# Rapor şablonundaki kademeye özgü sayılar (tur sınırı, üye ve yorumcu sayısı).
SABLON = {
    "hukuk-kurulu-dengeli": {
        "Uzlaşı sağlanamadı (5 tur)": "Uzlaşı sağlanamadı (3 tur)",
        "(10 üyenin hepsi)": "(6 üyenin hepsi)",
        "| 19 Yorumcu (": "| 12 Yorumcu (",
    },
    "hukuk-kurulu-hizli": {
        "Uzlaşı sağlanamadı (5 tur)": "Uzlaşı sağlanamadı (2 tur)",
        "(10 üyenin hepsi)": "(4 üyenin hepsi)",
        "| 19 Yorumcu (": "| 6 Yorumcu (",
    },
}


def blok(metin: str, ad: str) -> str:
    m = re.search(
        rf"<!-- ORTAK:{ad} BAŞLA -->\n(.*?)<!-- ORTAK:{ad} BİTİR -->", metin, re.S
    )
    if not m:
        raise SystemExit(f"'{ad}' işaretleri bulunamadı")
    return m.group(1)


def main() -> int:
    kontrol = "--kontrol" in sys.argv
    tam = (TAM / "SKILL.md").read_text(encoding="utf-8")
    farkli = []
    for klasor, degisim in KADEMELER.items():
        hedef = KOK / klasor / "SKILL.md"
        metin = hedef.read_text(encoding="utf-8")
        yeni = metin
        for ad in BLOKLAR:
            icerik = blok(tam, ad)
            for eski, yerine in degisim.items():
                icerik = icerik.replace(eski, yerine)
            blok(yeni, ad)  # işaretler hedefte de olmalı
            yeni = re.sub(
                rf"(<!-- ORTAK:{ad} BAŞLA -->\n).*?(<!-- ORTAK:{ad} BİTİR -->)",
                lambda m: m.group(1) + icerik + m.group(2),
                yeni,
                count=1,
                flags=re.S,
            )
        if yeni != metin:
            farkli.append(str(hedef.relative_to(KOK)))
            if not kontrol:
                hedef.write_text(yeni, encoding="utf-8")
        for kaynak in (TAM / "references").glob("*.md"):
            kopya = KOK / klasor / "references" / kaynak.name
            beklenen = kaynak.read_text(encoding="utf-8")
            if kaynak.name == "rapor-sablonu.md":
                for eski, yerine in SABLON[klasor].items():
                    if eski not in beklenen:
                        raise SystemExit(f"rapor-sablonu.md içinde '{eski}' bulunamadı")
                    beklenen = beklenen.replace(eski, yerine)
            if not kopya.exists() or kopya.read_text(encoding="utf-8") != beklenen:
                farkli.append(str(kopya.relative_to(KOK)))
                if not kontrol:
                    kopya.write_text(beklenen, encoding="utf-8")
        for kaynak in (TAM / "scripts").glob("*.py"):
            kopya = KOK / klasor / "scripts" / kaynak.name
            beklenen = kaynak.read_text(encoding="utf-8")
            if not kopya.exists() or kopya.read_text(encoding="utf-8") != beklenen:
                farkli.append(str(kopya.relative_to(KOK)))
                if not kontrol:
                    kopya.parent.mkdir(exist_ok=True)
                    kopya.write_text(beklenen, encoding="utf-8")
    if farkli:
        print(("Farklı: " if kontrol else "Güncellendi: ") + ", ".join(farkli))
        return 1 if kontrol else 0
    print("Üç kademe eşit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
