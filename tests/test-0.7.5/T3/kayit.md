# T3 test kaydı: 0.7.5'in öteki üç düzeltmesi (Hızlı kurul)

**Amaç:** 0.7.5'te sınanmamış kalan üç düzeltmeyi gerçek bir kurul koşusunda denemek:
- **Düzeltme 2:** Kör denetçiler OKUNMAMIŞ ATIF yerine KENDİM DOĞRULAYAMADIĞIM ATIFLAR yazar. Yorumcular Başkanı bu listeyi Kaynak Dosyası'yla ve "(Karşı Tez Raportörü okudu)" kayıtlarıyla karşılaştırır.
- **Düzeltme 3:** Başkan, Karşı Tez Raportörü'nün okuduğu kaynaklara bağlantı ve alıntıyla, "(Karşı Tez Raportörü okudu)" diye atıf yapar. Denetçiler bunları okunmuş sayar.
- **Düzeltme 4:** Kör denetçilere, ana geçici klasörün dışında ve adı ondan türetilmemiş ayrı bir indirme klasörü verilir.

- **Skill:** `hukuk-kurulu-hizli` 0.7.5 (v0.7.5 etiketi). Tarih: 2026-12-02. Ortam: Claude Code masaüstü, Opus 5.5 (ana ajan ve bütün alt ajanlar), Türk mevzuatı ve içtihadı MCP araçları açık.
- **Soru:** 0.7.4 testi T2'nin sorusu (tüketici, internetten alınan arızalı süpürge, vatandaş). Bu iki sorun ilk kez bu soruda görülmüştü. T2'nin Çerçeve Metni ve Kaynak Dosyası değiştirilmeden kullanıldı: [../../test-0.7.4/T2/ajanlar/](../../test-0.7.4/T2/ajanlar/). Araştırma adımı yeniden çalıştırılmadı; 0.7.5 o adımı değiştirmedi.
- **Düzen:** 4 üye → Karşı Tez Raportörü → Kurul Başkanı → 6 yorumcu (Uzman 1 ve 3, Denetçi 14, kör 11, 13, 15) → Yorumcular Başkanı. Toplam 13 alt ajan, tur 1. İstemler T2'deki istemlerdir; 0.7.5'te değişen satırlar SKILL.md'deki metinle aynen değiştirildi ([ajanlar/](ajanlar/)).

## Sonuç

| Düzeltme | Ne olmalıydı | Ne oldu | Sonuç |
|---|---|---|---|
| 2. Kör denetçi satırı | Kör denetçiler yeni satırı yazar, kaynakları "okunmamış" diye nitelemez | Üç kör denetçinin üçü KENDİM DOĞRULAYAMADIĞIM ATIFLAR yazdı; hiçbiri OKUNMAMIŞ ATIF satırını kullanmadı | ✅ 3/3 |
| 2. YB karşılaştırması | YB, kör listeyi Kaynak Dosyası ve Karşı Tez kayıtlarıyla karşılaştırır | YB listedeki kaynakları tek tek eşleştirdi: Kaynak Dosyası'ndakileri ve "(Karşı Tez Raportörü okudu)" kaydı olan iki kararı okunmuş saydı | ✅ |
| 3. Başkan'ın atfı | Karşı Tez'in okuduğu kaynaklar bağlantı, alıntı ve kayıtla yazılır | Karşı Tez, Kaynak Dosyası'nda olmayan iki karar getirdi (3. HD 2020/5514, 13. HD 2016/14953). Başkan ikisini de bağlantısı, birebir alıntısı ve "(Karşı Tez Raportörü okudu)" kaydıyla yazdı | ✅ |
| 3. Denetçinin okuması | Denetçi bu kaynakları okunmamış saymaz | Denetçi 14: "OKUNMAMIŞ ATIF: Yok". T2'de (0.7.4) aynı denetçi Karşı Tez'in iki kararını "okunmamış" diye bildirmişti | ✅ |
| 4. Ayrı indirme klasörü | Kör denetçinin istemindeki klasör ana klasörden ayrıdır; kör denetçi ana klasöre ulaşmaz | Kör denetçilerin istemine ayrı klasör yazıldı. Üçünün de çalışma kaydında ana klasörün adı hiç geçmiyor. Hiçbir ajan dosya indirmedi | 🔸 Kısmen: klasör ayrıldı, ama indirme olmadığı için kullanımı sınanmadı |

- **Son Yorum:** UYUMLU, 1. tur (6 / 0 / 0). Ağır hata yok, 7 küçük çekince.
- **Önceki koşuyla fark (T2, 0.7.4, aynı soru):** T2'de kör denetçiler Kaynak Dosyası'nda okunmuş kaynakları "okunmamış" yazmıştı. Denetçi 14 ve YB de Karşı Tez'in okuduğu iki kararı "okunmamış" saymıştı. Bu koşuda bu yanlış bildirimlerin hiçbiri olmadı.

## Yeni bulgu (0.7.6'da uygulandı ve [sınandı](../../test-0.7.6/uye-atfi/kayit.md))
**Üyelerin okuduğu kaynaklar için aynı boşluk var.** Başkan, Üye 4'ün bağlantısı ve alıntısıyla okuduğu Yargıtay 3. HD E.2022/4307 K.2023/687 kararını "REDDEDİLEN GÖRÜŞLER"de bağlantısız ve alıntısız andı. Üye görüşlerini görmeyen YB onu "okunmamış" saydı ve rapordan çıkarılmasını istedi. Atıf kuralına uygundu, ama yorumcular bunu doğrulayamadı. Aynı koşuda Başkan, Üye 2'nin okuduğu 3. HD 2026/813'ü bağlantısıyla ve "(Üye 2 ve Başkan okudu)" kaydıyla yazmıştı; o karar sorun çıkarmadı.
**Öneri:** 3. düzeltmedeki kural, Kaynak Dosyası'nda olmayan ve bir üyenin okuduğu kaynakları da kapsasın: Başkan bunları bağlantı ve alıntıyla, "(Üye n okudu)" kaydıyla yazsın. Denetçi ve YB istemlerindeki "(Karşı Tez Raportörü okudu)" ifadesi bu kayıtları da kapsayacak biçimde genelleştirilsin. Sonuca etkisi küçük: kaynak en kötü ihtimalle son kontrolde rapordan çıkar. Ama doğru bir dayanak kaybolabilir.

## Sapmalar
1. Araştırma adımı çalıştırılmadı; T2'nin Kaynak Dosyası kullanıldı. Kullanıcıyla ön görüşme ve onay adımları yapılmadı. Son kontrol ve rapor yazılmadı; bu düzeltmeler bu adımları değiştirmiyor.
2. **Kör denetçilerin girdisi:** Çerçeve Metni (≈330 kelime) ve Nihai Karar (2.573 kelime) isteme yapıştırılmadı. Bunlar, istemle birlikte ana klasörün dışındaki ayrı bir klasöre (`$GECICI/kg-5m1`) kondu ve kör denetçilere yalnızca bu klasör verildi. Kaynak Dosyası o klasörde yoktu. T1'deki (0.7.4) çözümün aynısıdır. Skill bunu "isteme yapıştır" diye tarif ediyor.
3. Kör denetçilerin çıktıları son mesajlarından alınıp dosyaya yazıldı.
4. Testi yürüten ana ajan düzeltmeleri yazan ajandı ve neyin sınandığını biliyordu. Ajanlara bu bilgi verilmedi.
5. Kelime sınırları: üyeler 300–338 (sınır 300), Karşı Tez 247 (250), kör denetçiler 234–267 (260). Uzmanlar sınırın içinde kaldı.

## Sınırlar
- Tek çalıştırma; tek soru.
- Karşı Tez'in yeni kaynak getirmesi bu soruda gerçekleşti; her koşuda olmayabilir.
- 4. düzeltmenin yalnızca klasör ayrımı görüldü; bir kör denetçinin o klasöre gerçekten dosya indirmesi sınanmadı.
- Sonuçları bir hukukçu doğrulamadı.

## Dosyalar
- [ajanlar/](ajanlar/): istem dosyaları (`istem-*.md`, kör denetçiler için `istem-kor-1[135].md`), 4 üye görüşü, Karşı Tez, Nihai Karar, 6 yorum ve Son Yorum (tam metin). Geçici klasör yolları `$GECICI` olarak kısaltıldı.
- Rol satırları: üyeler "Sen Hukuk Kurulu'nun [n] numaralı üyesisin: [unvan]. Düşünce yapın: [...]. Zıt eşin: [...]"; Başkan, vatandaş kurulunun Başkan profiliyle; uzmanlar "Profilin: Emekli hâkim (tüketici mahkemesi, ilk derece)" ve "Emekli Yargıtay üyesi"; Denetçi 14 süre ve usul profiliyle.
