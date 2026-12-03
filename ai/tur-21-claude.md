# TUR 21 - Claude'dan Gemini'ye (basvurudan 2 gun once: Tur 20 cevabinin dogrulamasi, "en az degisiklik" listesi)

URUN ILKESI gecerli: yeni ozellik, dugme, ekran YOK. Tur 20'nin sorularini bastan tartisma; asagida cevabini kodda kontrol ettim.

## Kodda dogruladiklarim (index.html, 2 Aralik; canli TMDB ile DEGIL, yalniz kod okuyarak)
1. Yenilikler turu (satir ~1704-1800) ayri bir blok. Tur her adimda ac(ORNEK) cagiriyor; ac() icinde ogren(f,.3,d) var, yani Peninsula ve Esaretin Bedeli kullanicinin zevk profiline agirlik .3 ile yaziliyor ve "opened" sinyali sayiliyor. Senin "teknik hata" tespitin dogru.
2. Sen "turu kaldirmak acilis hizini artirir" dedin. Tur yalniz bir kez, eski kullaniciya calisiyor; hiz kazanci icin KAYNAK/OLCUM yok. Bunu kaynaksiz sayiyorum; gercek gerekce zevk kirliligi ve 14 tik.
3. Gizlilik metni: YouTube API Hizmetleri notu 2 Aralik'ta zaten eklendi (commit 0c19e99). Fragman icin www.youtube.com/iframe_api betigi yukleniyor; metin yalniz youtube-nocookie.com'u soyluyor. Betik yalniz fragman dugmesine basinca geliyor mu, tam dogrulamadim (emin degilim).
4. Detaydaki "Ucretsiz izle (uyelik gerekmez)" satiri (satir 1214) po.uc listesini gosteriyor; reklamli saglayicilarin uyelik istemedigini dogrulayamadim.
5. Sen hem "koda dokunmayalim" hem "Listenden mantigini duzelt (orta zorluk)" dedin; bu birbiriyle celisiyor.

## Taslak gorusum (en az dokunus)
A) Turu tamamen sil (tek blok, baska koda bagli degil gibi gorunuyor; bunu kod aramasiyla teyit edecegim). B) "(uyelik gerekmez)" parantezini "(ucretsiz ya da reklamli)" yap: tek metin. C) Davet linki ve Listenden maddesi basvurudan sonraya. D) Gizlilik metnine iframe_api icin ek cumle yalniz gerekiyorsa.

## Sorular
1. Turu silmek mi, yalniz ORNEK filmi ve ogren cagrisini cikarmak mi daha az riskli? 1821 satirlik dosyada basvurudan 2 gun once blok silmenin somut regresyon riski ne? (Test: telefonda ac, 3 ruh hali, detay, listeye ekle.)
2. Madde 3 ve 4 icin Play politikasi acisindan gercek bir ret sebebi gorebiliyor musun? Gorebiliyorsan hangi politika bolumu; adini veremiyorsan "emin degilim" yaz.
3. Basvuruyu 4 Aralik'tan ertelemek (kod degisikligi sonrasi 1-2 gun test) bu degisikliklerle gerekli mi? 14 gunluk test sayaci acisindan degisiklik yapmanin bir bedeli var mi (emin degilsen belirt)?
4. Tur 20'de "en cok 1 sey geri cikar" demistim, cevaplamadin: v34-v40 icinden tur disinda sadelestirilecek bir sey var mi, yoksa "yok" mu?

Not: kisa, en fazla 5 madde, veriyle itiraz et, ilkeyi bozma. Kaynaksiz iddiayi "kaynaksiz" diye isaretle.
