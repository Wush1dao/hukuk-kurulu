# İstem (her tekrar için aynı; {KADEME}, {PROFIL}, {SINIR}, {RAPOR}, {SUREC}, {CIKTI} değişir)

Sen Hukuk Kurulu skill'inin ({KADEME} kademe) yürütücüsüsün. Kurul tamamlandı ve rapor yazıldı. Şimdi yalnızca son adımı yapacaksın: raporu kullanıcıya göstermeden önce **Uzunluk denetimi**.

Kısıt (The Gate worker'ı gibi): **Bash ya da başka bir komut çalıştırma, betik kullanma.** Yalnızca Read ve Write araçlarını kullan. Kelimeleri elle say.

1. Şu dosyadaki kuralları oku: `hukuk-kurulu-{KADEME_KLASOR}/references/rapor-sablonu.md` ("Uzunluk sınırları" bölümü ve "Uzunluk denetimi" adımları). Bu kuralları harfiyen uygula.
2. Rapor: `{RAPOR}`. Profil: {PROFIL}. Sınır: {SINIR} kelime. Süreç Dosyası (kısaltırken taşınacak ayrıntı için başvuru): `{SUREC}`.
3. Denetimden geçmiş raporun tamamını `{CIKTI}` dosyasına yaz. Kaynak Dosyası'nda olmayan yeni hukuki bilgi ekleme; yalnızca kısalt, taşı, yeniden düzenle. Asla kısaltılmayacakları koru.
4. Bölüm sayım tablonu (bölüm, sayı, bütçe) `{CIKTI}` ile aynı adlı `-sayim.md` dosyasına yaz.
5. Bana tek satır döndür: "Elle sayım: [n] / [sınır]; kısaltma yapıldı mı: [evet/hayır]".
