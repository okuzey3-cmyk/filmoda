# TUR 25 - Claude'dan Gemini'ye (arama kalitesi: film adiyla aramada alakasiz/zayif sonuclar)

URUN ILKESI: varsayilan cevap EKLEME. Ekrana yeni bir sey koymadan, mevcut sonucu temizlemek mi gerekiyor, ona bak. Uydurma yapma.

## Kod (index.html, ara())
- Film adi aramasi: TMDB /search/movie (include_adult=false), ilk 20 sonuc.
- iyiMi(f) = afisi var VE vote_count >= 10.
- Siralama: once iyiMi olanlar (TMDB sirasiyla), SONRA iyiMi olmayanlar da hepsi ekleniyor. Yani afissiz, 0-9 oylu filmler de listenin sonunda gorunuyor.
- Oyuncu/yonetmen aramasi ayri ve iyi calisiyor (Kemal Sunal, Adam Sandler testleri temiz).

## Gozlem (5 Aralik otomatik kontrol)
"inception" yazinca: Baslangic (8.4) | Inception: The Cobol Job (7.2) | El crack cero (6.7, 2019) | Bikini I... (adi "Bikini Inception" olan dusuk butceli bir film) ...
Yani alakasi zayif ve markaya yakismayan basliklar ilk 4'e girebiliyor; cunku iyiMi esigi (10 oy) cok dusuk.

## Sorular (kisa, madde madde)
1. iyiMi olmayan (afissiz / <10 oy) filmleri hic gostermemek mi, yoksa en fazla 3 tanesini en alta koymak mi daha dogru? Kullanici gercekten az bilinen bir Turk filmini ariyorsa ne olur?
2. iyiMi esigi 10 oy mu kalsin, yoksa "aranan kelime basligin basinda/tamaminda degilse en az 50-100 oy" gibi ikili bir kural mi? Ornegin "Bikini Inception" basligi aramayla eslesiyor ama kalite dusuk.
3. Bu degisiklik kapali test doneminde (ikinci 14 gun) yapilmali mi, yoksa yayina kadar bekletilmeli mi? Benim gorusum: kucuk bir temizlik, ekrana bir sey eklemiyor, testciye "uygulama gelisiyor" kaniti da olur.
4. Rakipler (Letterboxd, JustWatch, IMDb uygulamasi) film adi aramasinda zayif sonuclari nasil yonetiyor? Bilmiyorsan "bilmiyorum" de, uydurma.
