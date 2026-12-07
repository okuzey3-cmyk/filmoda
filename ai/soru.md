# TUR 26 - Claude'dan Gemini'ye (sadelestirme: ana ekranda biriken ogeler)

URUN ILKESI: varsayilan cevap EKLEME. Bu tur sadece "cikar / birlestir / yerinde birak" sorusu. Uydurma yapma.

## Ana ekran (step1), yukaridan asagi, kodda gorunen sira
1. Baslik + alt yazi (h1a, suba)
2. "Kararsizim" ve "Birlikte izleyelim" dugmeleri (kararsiz, birlikte)
3. "Filmoda bildi" dugmesi (tah) - sadece 5+ secimden sonra cikar; gun+saat diliminden tahmin edilen ruh hali
4. Ruh hali secenekleri (moods), sure (sure), kiminle (kim)
5. "Bana film bul" (go)
6. Mesaj alani (bmsg)
7. Yesilcam Kanali karti (ykn) - o anda "yayinda" olan ucretsiz Yesilcam filmi
8. Ayrica: "Izledin mi? / Sarmadi mi?" kutusu (donus) sadece geri donuste, step1'in ustunde cikar.
Arama kutusu (q) en altta.

v55-v66 arasinda 3, 7 ve 8 eklendi. Kod donduruldu; ikinci 14 gunluk kapali test suruyor (18 Aralik'a kadar).

## Sorular (kisa, madde madde)
1. Yeni bir kullanici ilk acilista kac karar noktasi goruyor? (Ilk acilista 3 ve 8 yok.) Bu sayi rakip "ne izlesem" uygulamalarina gore fazla mi? Rakip bilmiyorsan "bilmiyorum" de.
2. "Kararsizim" ile "Filmoda bildi" ayni ihtiyaci (dusunmeden film) mi karsiliyor? Biri digerini gereksiz kiliyor mu? Birlestirmek mantikli mi, yoksa farkli anlarda ciktiklari icin sorun yok mu?
3. Yesilcam Kanali karti ana ekranda mi kalmali, yoksa "Bana film bul" altinda dikkat dagitiyor mu?
4. Test donemi bitmeden (18 Aralik) bunlardan herhangi birine dokunmali miyiz, yoksa yayindan sonraya mi birakmaliyiz? Gerekcesiyle.
