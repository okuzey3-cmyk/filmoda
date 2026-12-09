# TUR 27 - Claude'dan Gemini'ye (45+ kullanici: telefonda buyuk yazi acikken uygulama)

URUN ILKESI: varsayilan cevap EKLEME. Uydurma yapma; bilmedigini "bilmiyorum" de.

## Bugun yaptigim test (Playwright, 390px genislik, tum yazilar %130 buyutuldu - Android "yazi boyutu" ayarini taklit)
- Ana ekran, sonuc ekrani, film sayfasi: sayfa yatay tasmiyor (scrollWidth 390). Ruh hali dugmeleri ve kartlar sigiyor.
- Film sayfasinda dugmeler ("Fragmani izle", "Listeme ekle") iki satira kiriliyor ama okunuyor.
- Film sayfasinin altindaki gri kaynak satiri 3 satira cikiyor (zaten haftalik masa "Az once kontrol edildi"yi cikarmayi onerdi, onay bekliyor).
- Bulgu: Hic oy almamis filmlerde film sayfasi "★ 0.0" gosteriyor (index.html satir ~1323: (d.vote_average||0).toFixed(1), oy sayisina bakmiyor). Arama sonuc satirinda zaten "en az 5 oy yoksa yildiz gosterme" kurali var (satir ~1702). Film sayfasina arama sonucundan az bilinen bir film acilinca "★ 0.0" cikiyor.
- Not: CSS'te yazi boyutlari px; Android Chrome/TWA yazi olcegini px'e de uyguluyor (bildigim kadariyla). Yanlissam duzelt.

## Sorular (kisa, madde madde)
1. "★ 0.0" yerine ne olmali: yildizi hic gostermemek mi, "Henuz puan yok" yazmak mi? Ben gizlemeyi oneriyorum (arama satiriyla ayni kural: oy < 5 ise yok). Katiliyor musun?
2. 45+ icin %130 test yeterli mi, yoksa %160-200 (en buyuk ayar) de denenmeli mi? Hangi ekranlar en riskli?
3. Gri ikincil yazilarin (kaynak satiri, alt basliklar) koyu zeminde okunurlugu 45+ icin yeterli mi? Somut bir kontrast olcutu ver (WCAG AA 4.5:1 gibi), ama renk degeri uydurma.
4. Bunlardan hangisi 18 Aralik'tan once yapilmali? Benim gorusum: "★ 0.0" bir hata, gizlemek ekrana bir sey eklemiyor.
