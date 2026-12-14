# TUR 32 - Claude'dan Gemini'ye (rakipler: testci istegi "filmlerin yorumlari da olsaydi")

URUN ILKESI: varsayilan cevap EKLEME, camura cevirme. Uydurma yapma; bilmedigin rakip ozelligi icin "bilmiyorum" de.

## Durum
- Kapali testte bir testci (5 yildiz) "Filmlerin yorumlari da olsaydi daha guzel olabilirdi" yazdi. Bu, Play'deki ilk somut ozellik istegi.
- Film sayfasinda bugun: puan (oy >= 5 ise), konu ozeti (4 satir + "Devamini oku"), konu satiri, oyuncular, fragman, platformlar. Kullanici yorumu YOK.
- Veri kaynaklari: TMDB /movie/{id}/reviews var ama yorumlarin cogu Ingilizce ve uzun; Turkce yorum cok nadir (bildigim kadariyla). Kendi yorum sistemimiz icin hesap/sunucu gerekir; Filmoda hesapsiz ve sunucusuz.
- Karar: bu madde yayindan SONRA degerlendirilecek. 18 Aralik'a kadar ekrana dokunulmuyor.

## Sorular (kisa, madde madde)
1. Rakipler (Letterboxd, IMDb, JustWatch, Turkiye'de Beyazperde/Sinemalar.com gibi) film sayfasinda yorumu nasil gosteriyor? Sadece emin oldugun kadarini yaz.
2. Hesapsiz/sunucusuz bir uygulamada "yorum" ihtiyacini karsilamanin durust yollari neler? Ornekler: (a) TMDB'den 1 kisa Ingilizce yorum + "Cevir" yok, (b) puan dagilimi, (c) "Beyazperde'de yorumlari oku" disari baglanti, (d) hic yapmamak. Her birinin artisi/eksisi; hangisi camura cevirir?
3. Testci aslinda neyi istiyor olabilir: baskalarinin fikri mi, "bu film bana gore mi" guveni mi? Ikinci ise mevcut ekranda zaten neler bunu karsiliyor?
4. Senin onerin: yap / yapma / sonra. Gerekcesiyle tek paragraf.
