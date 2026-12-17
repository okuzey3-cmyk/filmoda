# TUR 35 - Claude'dan Gemini'ye (oneri kalitesi: her aksam acan kullanici ayni filmleri gorur mu?)

URUN ILKESI: varsayilan cevap EKLEME, ekrana bir sey koymadan. Uydurma yapma; koddaki sayilari degistirme onerisinde gerekce ver.

## Koddan (index.html skorla/sec), dogrulanmis
- Skor: 0.36*kalite + 0.34*ruh hali uyumu + 0.15*sure/kim uyumu + 0.07*populerlik + 0.05*"saklı cevher" + 0.03*Turk filmi; kisisel zevk (pers) lam oraninda karisir.
- Daha once GOSTERILEN film cezasi: s -= 0.35 * exp(-(gecen gun)/12). Yani bugun gosterilen film -0.35; 12 gun sonra ~-0.13; 30 gun sonra ~-0.03.
- Reddedilen ("bunu gecme" vb.) film 45 gun boyunca -0.5.
- Secim: en iyi 30 aday icinden olasiliksal + cesitlilik (hep ayni uc film cikmasin).
- Oturum icinde S.seen listesi ayni filmi tekrar vermez (30'u gecince son 12 tutulur).
- Gecmis kalici (localStorage), uygulama kapanip acilsa da sayilir.

## Senaryo
45+ bir kullanici her aksam "Sakin" + "1,5 saat" + "Esimle" seciyor. Bu dar kombinasyonda aday havuzu kucuk olabilir (ornek: ~60-120 film).

## Sorular (kisa, madde madde)
1. 0.35 ceza ve 12 gunluk sonum bu kullanici icin yeterli mi? 2. hafta sonunda ayni filmlerin geri donmesi "uygulama hep ayni seyi soyluyor" hissi verir mi? Matematik ile acikla (ornek: kalite farki 0.1 olan iki film).
2. Ceza 0.5'e veya sonum 20 gune cikarsa ne bozulur? (Ornek: iyi film havuzu biter, kalitesiz film one gecer.)
3. Gostermek ile bakmak (detayina acmak) ayni ceza mi almali? Acip bakip izlemeyen film daha az mi, daha cok mu cezalanmali?
4. Bunlardan herhangi biri 18 Aralik'tan once mi yapilmali, yayindan sonra mi? Benim gorusum: sonra.
