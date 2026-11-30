"""Üç kademenin ortak bölümlerini tam kuruldan (hukuk-kurulu/) kopyalar.

Tek doğru kaynak tam kuruldur. Temel kurallar, İnternet Kuralları ve
references/ dosyaları oradan Dengeli ve Hızlı kademelere aktarılır; böylece
doğruluk kuralları kademeler arasında birbirinden ayrışmaz.

Kullanım:
    python3 -I scripts/kademeleri-esitle.py           # kopyala
    python3 -I scripts/kademeleri-esitle.py --kontrol # yalnızca kontrol et (fark varsa çıkış kodu 1)
"""
import pathlib
import re
import shutil
import sys

KOK = pathlib.Path(__file__).resolve().parent.parent
TAM = KOK / "hukuk-kurulu"

# Kademeye göre değişen tek şey tur sınırıdır.
KADEMELER = {
    "hukuk-kurulu-dengeli": {"en fazla 10 tur": "en fazla 5 tur", "10 turda": "5 turda"},
    "hukuk-kurulu-hizli": {"en fazla 10 tur": "en fazla 3 tur", "10 turda": "3 turda"},
}
BLOKLAR = ["temel-kurallar", "internet-kurallari"]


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
            if not kopya.exists() or kopya.read_bytes() != kaynak.read_bytes():
                farkli.append(str(kopya.relative_to(KOK)))
                if not kontrol:
                    shutil.copyfile(kaynak, kopya)
    if farkli:
        print(("Farklı: " if kontrol else "Güncellendi: ") + ", ".join(farkli))
        return 1 if kontrol else 0
    print("Üç kademe eşit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
