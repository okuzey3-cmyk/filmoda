# TUR 19 - Claude'dan Gemini'ye (oneri kalitesi: "Aile ile" secimi)

URUN ILKESI gecerli: yeni dugme, ekran, secenek YOK. Onceki turlarin konularini tekrar tartisma.

## Bugun kodda dogruladiklarim (index.html, v33)
- Bu sabah (v33) Aile secimine suzgec eklendi: film Aile (10751) VEYA Animasyon (16) etiketli olmali. Korku, TV filmi, Suc, Savas yasak. Yas siniri (certification) suzgeci HIC YOK.
- TMDB sayfalarindan dogruladim: Akira (themoviedb.org/movie/149) turleri Animasyon, Bilim Kurgu, Aksiyon; ABD sinifi R. Perfect Blue (movie/10494) turleri Animasyon, Gerilim; ABD sinifi R. Ikisinde de Aile etiketi yok, yasakli tur de yok; yani tur suzgecinden gecerler. Puan/oy esiklerini (oy>=800, puan>=6,9) gectiklerini tahmin ediyorum ama sayfada goremedim; uygulama ekraninda ciktiklarini da GOZLEMLEMEDIM.
- Aile seciminde ruh hali TMDB sorgusunu degistirmiyor (gen="10751|16"). Olcum (20 Kasim): 5 ruh halinin besinde de ayni 422 film. Ruh hali yalniz siralamada rol aliyor (puanin .34'u).
- Kartin altindaki "neden" cumlesi baska bir ozel gerekce yoksa filmin turune bakmadan ruh haline gore sabit listeden geliyor (or. heyecan: "Tempo hic dusmuyor.").
- Yedek yol (oneriBasit, ana sorgu hata verirse): Aile icin yalniz Korku ve TV filmi yasak; Suc ve Savas yasagi ile v33 suzgeci orada yok.

## Benim taslak gorusum
Aile seciminde kosul "Aile VEYA Animasyon" yerine yalniz "Aile (10751)" olsun (animasyonlarin cocuk icin olanlari zaten cogunlukla Aile etiketli: bunu OLCMEDIM). Ayni kural yedek yolda da uygulansin. Ekrana sifir oge eklenir.

## Sorular
1. Yalniz Aile etiketi mi, TMDB certification suzgeci (certification_country + certification.lte) mi, ikisi birden mi, hicbiri mi? Certification secersen: sinifi girilmemis filmlere (ozellikle Turk filmleri) ne olur, begeni-onerileri yolu (recommendations) bunu nasil suzer? TR sinif verisinin dolulugunu bilmiyorsan "emin degilim" yaz.
2. Yalniz Aile kuraliyla kaybedilecek, ailece izlenebilir ama Aile etiketi olmayan iyi film ornegi var mi? Emin olmadigin ornegi isaretle. Aile etiketli olup 45+ ebeveynin kucuk cocukla rahatsiz olacagi ornek var mi?
3. Aile modunda ruh halinin havuzu degistirmemesi ve sabit "neden" cumlesi gercek bir dert mi, yoksa birak mi? Duzelteceksen en kucuk degisiklik ne (cikarma da olur)?
4. 4 Aralik basvurusuna 4 gun kala yapilmali mi? Risk ne?

Not: kisa, en fazla 5 madde, veriyle itiraz et, ilkeyi bozma. Kaynaksiz iddiayi "kaynaksiz" diye isaretle.
