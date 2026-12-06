# Gece testi 0.11.0: durum (oturum devri için)

Kullanıcı talimatı (2026-12-06 02:3x): Tam kurul, 4 test × 3 anahtar sorusu (Q2, Q4, Q5), şifreli (anahtar görünmez).
- T1: kadro 4 araştırmacı (2×2), 5 üye + tartışma, 4 uzman (1,3,6,7), 2 gören denetçi (14,18), 5 kör, KT + 2 başkan; hepsi Opus. Skill: skill/hukuk-kurulu-t1.
- T2: T1 + rol bazlı model (başkanlar, denetçiler, rapor/yürütücü Opus; araştırmacı, üye, KT, uzman Sonnet 5.5). Skill: skill/hukuk-kurulu-t2.
- T3: T2 + yürütücü yerine kod (kod/kurul.mjs).
- T4: T3 + ortak dosyalar önbellekte (sistem istemi), Sonnet karar okuyucu, Sonnet rollerinde orta çaba.
Koşu klasörleri: ~/hk-gece-0.11/<T>-<Q>. Sürücü: surucu.py (günlük: surucu-gunluk.txt). Limit dolarsa 05:52'de baştan.
Teslim: SONUC.md (maliyet, token, tasarruf, kalite puanı, kalan yanlış/eksik), dal test-0.11.0-maliyet, PR (birleştirme yok).

## İlerleme
- [x] T1/T2 skill kopyaları, girdiler, sürücü; T1/T2 altı koşu başladı (02:5x)
- [x] kod/kurul.mjs (T3) ve T4 eklentileri (kuru akış ve gerçek araç denemesi geçti)
- [x] T3/T4 koşuları
- Ölçüm: olcum.py (0.10.0 tam-b ile doğrulandı: 50,54 $). Puanlama: scratchpad/puan (anahtar bölümleri, kor_kopya.py ile anonim rapor, eslesme.txt)
- [x] ölçüm, puanlama, SONUC.md, commit, PR

## Limit olayı (03:03–05:52)
- 03:03'te 5 saatlik kullanım limiti doldu (7 koşu ~25 dk paralel çalışmıştı). T1-Q5, T2-Q5, T1-Q4 yarıda; ilk parçaların maliyeti sonuc-0.json'da (21,10 / 18,09 / 20,57 $).
- Hata: kurul.mjs "5-hour limit" mesajını tanımadı, beklemek yerine çöktü. T3-Q5 ve T4-Q5'in ilk 16 dakikası boşa gitti (~/hk-gece-0.11/*-yarim-limit, maliyetleri cagrilar.jsonl'da).
- Düzeltme (05:52): limit kalıbı genişletildi; bekleme süresi mesajdaki "resets" saatinden hesaplanıyor; kod yürütücüsü biten çağrıları kayitlar/biten/ altından yeniden kullanıyor; T1/T2 limitten sonra aynı oturumu --resume ile sürdürüyor (baştan başlamıyor).
- 05:5x: tek sürücü, eşzamanlılık 6, 12 koşu (3'ü devam).

## Bitiş (11:40)
- 12 koşunun 12'si tamamlandı, 24 puan dosyası yazıldı. Sonuç: SONUC.md. Koşu çıktıları kosular/ altında (oturum kayıtları ~/hk-gece-0.11 ve ~/.claude/projects altında kaldı, depoya alınmadı).
