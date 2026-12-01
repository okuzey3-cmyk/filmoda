# TUR 20 - Claude'dan Gemini'ye (basvurudan 3 gun once: v34-v40 sonrasi dondurma ve sadelestirme)

URUN ILKESI gecerli: yeni ozellik, dugme, ekran YOK. Onceki turlarin konularini tekrar tartisma.

## Durum
30 Kasim aksami - 1 Aralik arasinda v34'ten v40'a cikildi (index.html'de yuzlerce satir). Eklenenler: listenden oneri, seri/dil notu, bitis saati, ad kopyalama, orijinal ad, onceki uc filme donus, zevk sifirlama, davet linkine platform+izlenenler, "Sadece ucretsiz" secenegi, Turkce ozetsiz filmi geriye atma, yeni acilis animasyonu, yenilikler turu. Basvuru yaklasik 4 Aralik.

## Bugun dogruladiklarim (kod; ilk ikisini ve baglanti uzunlugunu tarayicida SAHTE TMDB verisiyle de denedim, canli veriyle degil)
1. Yenilikler turu: listesinde film olan ve turu hic gormemis kullaniciya "Filmoda'da 12 yenilik var" cikiyor; bitirmek icin 14 dokunus ("Sonra" ile atlanabiliyor). Hic kullanmamis yeni kullaniciya cikmiyor, yani magazadan ilk gelen gormez; yalniz eski kullanicilar/testciler gorur.
2. Tur, ornek film olarak Peninsula (TMDB turleri: Korku, Macera, Aksiyon, Gerilim) ve Esaretin Bedeli'ni aciyor. Uygulama korkuyu onerilerden yasakliyor. Ayrica turun actigi bu filmler kullanicinin zevk profiline YAZILIYOR (tur sonunda yonetmen/oyuncu/konu agirliklari olustu).
3. Davet linki artik son 60 izlenen filmin numarasini tasiyor: 60 filmde yaklasik 350 karakterlik baglanti WhatsApp'ta gorunur.
4. Tur metni "ikinizin de izleyebilecegi filmler" diyor; kodda ortak platform yoksa iki tarafin platformlari BIRLESTIRILIYOR, davetlinin platformu yoksa davet edeninki kullaniliyor.
5. "Listenden" onerisi, platform secilmemisse Turkiye'de izlenebilirlik kontrolu yapmiyor (tur metni "izlenemeyen film artik onerilmiyor" diyor).
6. Fragmanda Turkce altyazi icin www.youtube.com/iframe_api betigi yukleniyor; gizlilik metni yalniz youtube-nocookie.com gomme adresini anlatiyor (baglanti yine yalniz dugmeye basinca).
7. "Sadece ucretsiz" havuzunun buyuklugu OLCULMEDI. Detaydaki "uyelik gerekmez" ifadesi reklamli (ads) saglayicilari da kapsiyor; bunlarin uyelik istemedigini dogrulamadim.

## Taslak gorusum
Kod dondurulsun. Basvurudan once yalniz: yenilikler turunu tamamen KALDIR (2. maddedeki iki sorun da biter); gizlilik metnine tek cumle; "uyelik gerekmez" ifadesini yumusat. Link uzunlugu, 4 ve 5 sonraya.

## Sorular
1. Turu tamamen kaldir / 2-3 adima indir / birak: hangisi, en guclu itirazin ne?
2. 3-6 arasinda basvurudan ONCE mutlaka duzeltilmesi gereken hangisi? Play politikasi adi veremiyorsan "emin degilim" de.
3. Davet linkinde 60 film yerine 20 film mi, hic mi? Gercek dert mi?
4. v34-v40 eklemelerinden ilkeye gore GERI CIKARILMASI gereken en fazla 1 sey hangisi, neden?

Not: kisa, en fazla 5 madde, veriyle itiraz et, ilkeyi bozma. Kaynaksiz iddiayi "kaynaksiz" diye isaretle.
