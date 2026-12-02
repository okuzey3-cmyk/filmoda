import urllib.parse
from playwright.sync_api import sync_playwright
K=[("s4-ana","Bu akşam<br><em>ne izlesem?</em>","Ruh halini seç, 20 saniyede sana göre 3 film. Zamanla seni tanır."),
("s4-sonuc","Sana göre<br><em>üç film</em>","Her birinin neden seçildiği altında yazılı."),
("s4-kanal","Yeşilçam Kanalı<br><em>şu an yayında</em>","Dokun, tam o dakikadan izle. Herkes aynı anda aynı filmi görür."),
("s4-detay","Filmi bir bakışta<br><em>tanı</em>","Süre, kaçta biteceği, yaş sınırı ve Türkçe özet."),
("s4-detay2","Nerede izleneceği<br><em>hazır</em>","Netflix'ten TOD'a, Türkiye'deki platformlar tek ekranda."),
("s4-secki","Üç filmi<br><em>sevdiğine gönder</em>","Tek bağlantı. Karşı taraf uygulamayı indirmeden açar."),
("s4-ara1975","Bir yıl yaz,<br><em>zamanda yolculuk</em>","1975 yaz, o yıl sinemalarda olan Türk filmleri gelsin."),
("s4-plat_uc","Üyeliğin<br><em>mi yok?</em>","Tek dokunuşla sadece ücretsiz izlenebilen filmler.")]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1080,"height":1920})
    for i,(im,h,s) in enumerate(K,1):
        pg.goto("file:///home/claude/mg/kart.html?"+urllib.parse.urlencode({"h":h,"s":s,"i":im+".png"}))
        pg.wait_for_function("window.hazir===1");pg.wait_for_timeout(400)
        pg.screenshot(path=f"/home/claude/mg/v3/filmoda-magaza-{i}.png");print("ok",i)
    b.close()
