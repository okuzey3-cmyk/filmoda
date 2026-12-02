# Filmoda genel kontrol: gercek TMDB verisiyle butun akislari dolasir, tuhaf seyleri raporlar (tek seferlik/elle).
import functools, http.server, os, socketserver, threading, json, re
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 8197), functools.partial(Q, directory="."))
threading.Thread(target=srv.serve_forever, daemon=True).start()
OUT="ai/kontrol";os.makedirs(OUT,exist_ok=True)
R=[];SN=[0]
def not_(t,*a):R.append(t+" "+" ".join(str(x) for x in a));print(R[-1],flush=True)
KOTU=re.compile(r"undefined|NaN|\[object|\bnull\b")
def tara(pg,yer):
    t=pg.evaluate("document.body.innerText")
    m=KOTU.findall(t)
    if m:not_("HATA metin",yer,m[:3]);snap(pg,yer)
    ow=pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
    if ow>2:not_("HATA tasma",yer,ow);snap(pg,yer)
def snap(pg,ad):
    SN[0]+=1;pg.screenshot(path=f"{OUT}/{SN[0]:02d}-{re.sub('[^a-z0-9]+','-',ad.lower())[:40]}.png")
def yeni(b,st=None,url="",w=360,h=640):
    c=b.new_context(viewport={"width":w,"height":h},device_scale_factor=2,is_mobile=True,has_touch=True,locale="tr-TR")
    pg=c.new_page();pg.hata=[]
    pg.on("pageerror",lambda e:(pg.hata.append(str(e)),not_("HATA js",str(e)[:160])))
    pg.on("console",lambda m:m.type=="error" and "Failed to load resource" not in m.text and not_("UYARI konsol",m.text[:160]))
    ini="localStorage.setItem('filmoda_intro','1');localStorage.setItem('filmoda_yenilik','1.4');sessionStorage.setItem('filmoda_acilis','1');"
    if st:ini+="localStorage.setItem('filmoda2',%s);"%json.dumps(json.dumps(st))
    pg.add_init_script(ini);pg.goto("http://127.0.0.1:8197/index.html"+url);pg.wait_for_selector("#moods .mood",timeout=20000);pg.wait_for_timeout(1200)
    pg.evaluate("var k=document.getElementById('bayk');if(k&&!document.getElementById('bay').classList.contains('hide'))k.click()")
    return pg
def sonuc(pg,yer,n=3):
    try:pg.wait_for_function("()=>document.querySelectorAll('#rail .card').length>0||document.querySelector('#rail .msg, #rail .empty')",timeout=30000)
    except Exception:not_("HATA sonuc gelmedi",yer);snap(pg,yer);return []
    pg.wait_for_timeout(700)
    kart=pg.evaluate("[...document.querySelectorAll('#rail .card')].map(c=>({t:(c.querySelector('h3')||{}).innerText||'',w:(c.querySelector('.why')||{}).innerText||''}))")
    if len(kart)!=n:not_("HATA kart sayisi",yer,len(kart),"beklenen",n);snap(pg,yer)
    ts=[k["t"] for k in kart]
    if len(set(ts))!=len(ts):not_("HATA ayni film iki kez",yer,ts)
    for k in kart:
        if not k["w"].strip():not_("UYARI neden yazisi bos",yer,k["t"])
    tara(pg,yer);return kart
def detay_ac(pg,i,yer):
    pg.evaluate(f"document.querySelectorAll('#rail .card')[{i}].click()")
    try:pg.wait_for_selector("#fad",timeout=20000)
    except Exception:not_("HATA detay acilmadi",yer);snap(pg,yer);return None
    pg.wait_for_timeout(1500)
    d=pg.evaluate("""()=>{const s=document.getElementById('sheet');return {ad:document.getElementById('fad').innerText,tur:[...s.querySelectorAll('.tags span,.genres span,.chip')].map(x=>x.innerText),
      ozet:(s.querySelector('.ov,.overview,p')||{}).innerText||'',kisi:!!s.querySelector('.kisi'),pl:(s.querySelector('.plat')||{}).innerText||'',txt:s.innerText}}""")
    if not d["ad"].strip():not_("HATA detay baslik bos",yer)
    if not d["kisi"]:not_("UYARI oyuncu satiri yok",yer,d["ad"])
    tara(pg,yer+" detay");return d
def kapat(pg):
    pg.evaluate("var c=document.getElementById('cl');c&&c.click()");pg.wait_for_timeout(600)
with sync_playwright() as p:
    b=p.chromium.launch()
    moods=None
    # 1) her ruh hali x her kiminle
    pg=yeni(b);moods=pg.evaluate("[...document.querySelectorAll('#moods .mood')].map(m=>m.innerText.split('\\n')[0])");pg.close()
    not_("BILGI ruh halleri",moods)
    kims=["Tek başıma","İki kişi","Arkadaşlarla","Aile ile"]
    for mi,m in enumerate(moods):
        for ki,k in enumerate(kims):
            yer=f"{m}/{k}";pg=yeni(b)
            pg.evaluate(f"document.querySelectorAll('#moods .mood')[{mi}].click()");pg.wait_for_timeout(300)
            pg.evaluate(f"document.querySelectorAll('#kim button, #kim .chip')[{ki}].click()");pg.click("#go")
            kart=sonuc(pg,yer);not_("SONUC",yer,[x["t"] for x in kart])
            if kart and (mi+ki)%3==0:
                d=detay_ac(pg,0,yer)
                if d and k=="Aile ile" and "Aile" not in d["txt"] and not any(x in d["txt"] for x in ["Genel izleyici","7+"]):not_("HATA aile modunda ne aile turu ne de genel/7+ yas siniri var",yer,d["ad"])
                kapat(pg)
            if mi==0 and ki==0:
                pg.click("#again");kart2=sonuc(pg,yer+" baska");vis=pg.is_visible("#onc")
                if not vis:not_("HATA onceki uce don gorunmuyor")
                else:
                    pg.click("#onc");pg.wait_for_timeout(800);k3=[x["t"] for x in sonuc(pg,yer+" onceki")]
                    if k3!=[x["t"] for x in kart]:not_("HATA onceki uce don ayni filmleri getirmedi",k3)
            pg.close()
    # 2) kararsizim
    pg=yeni(b);pg.click("#kararsiz");sonuc(pg,"kararsiz",1);pg.click("#again");pg.wait_for_timeout(300)
    sk=pg.evaluate("document.querySelectorAll('#rail .skeleton').length")
    if sk>1:not_("HATA kararsiz iskelet",sk)
    sonuc(pg,"kararsiz baska",1)
    if pg.is_visible("#onc") and "üç" in pg.inner_text("#onc"):not_("HATA kararsiz onc yazisi")
    d=detay_ac(pg,0,"kararsiz");snap(pg,"kararsiz-detay");kapat(pg);pg.close()
    # 4) sadece Netflix
    pg=yeni(b);pg.click("#plb");pg.wait_for_selector("#ucb")
    pg.evaluate("[...document.querySelectorAll('.pfs .chip')].find(x=>x.innerText.trim()==='Netflix').click()");pg.wait_for_timeout(300);kapat(pg)
    pg.evaluate("document.querySelectorAll('#moods .mood')[1].click()");pg.wait_for_timeout(300);pg.evaluate("document.querySelectorAll('#kim button, #kim .chip')[0].click()");pg.click("#go");kart=sonuc(pg,"netflix")
    for i in range(min(3,len(kart))):
        d=detay_ac(pg,i,"netflix")
        if d and "Netflix" not in d["txt"]:not_("HATA Netflix secili ama film Netflix'te gorunmuyor",d["ad"],d["pl"][:80])
        if i==0:
            pg.evaluate("document.getElementById('ad').click()");pg.wait_for_timeout(300)
            # oyuncuya dokun -> geri
            if pg.query_selector(".kisi button"):
                pg.click(".kisi button");pg.wait_for_timeout(2500);n=pg.evaluate("document.querySelectorAll('#sonuc .row, #sonuc .sr, #sonuc button.r, #sonuc > div').length")
                snap(pg,"oyuncu-listesi")
                if pg.query_selector(".kbar button"):
                    pg.click(".kbar button");pg.wait_for_timeout(1500)
                    if not pg.evaluate("document.getElementById('sheet').classList.contains('on')"):not_("HATA oyuncu listesinden geri donunce film acilmadi")
                else:not_("HATA oyuncu listesinde X yok")
        else: pg.evaluate("document.getElementById('ad').click()");pg.wait_for_timeout(300)
        kapat(pg)
    pg.click("#plb");pg.wait_for_selector("#ucb");pg.wait_for_timeout(2500);snap(pg,"platformlarim-liste-ozeti")
    if not pg.query_selector(".lo"):not_("UYARI liste ozeti gorunmedi (liste verisi yeni olabilir)")
    kapat(pg)
    pg.click("#n-liste");pg.wait_for_timeout(1500);tara(pg,"listem");snap(pg,"listem");pg.close()
    # 5) arama
    for q in ["Kemal Sunal","Hababam","Adam Sandler","inception","xqzv"]:
        pg=yeni(b);pg.click("#n-ara");pg.fill("#q",q);pg.wait_for_timeout(3500);t=pg.inner_text("#sonuc");not_("ARAMA",q,"->",t[:90].replace("\n"," | "));tara(pg,"arama "+q);pg.close()
    # 6) birlikte (davetli)
    pg=yeni(b,url="?b=heyecan");pg.wait_for_timeout(800);pg.evaluate("document.querySelectorAll('#moods .mood')[1].click()");pg.wait_for_timeout(300)
    pg.evaluate("var k=document.querySelectorAll('#kim button, #kim .chip');k.length&&k[0].click()");pg.wait_for_timeout(200);pg.click("#go");kart=sonuc(pg,"birlikte");snap(pg,"birlikte");pg.close()
    # 7) kucuk ekran ve buyuk yazi
    pg=yeni(b,w=320,h=568);tara(pg,"kucuk ekran ana");pg.evaluate("document.querySelectorAll('#moods .mood')[0].click()");pg.wait_for_timeout(300);pg.evaluate("document.querySelectorAll('#kim button, #kim .chip')[0].click()");pg.click("#go");sonuc(pg,"kucuk ekran");snap(pg,"kucuk-ekran");detay_ac(pg,0,"kucuk ekran");snap(pg,"kucuk-ekran-detay");pg.close()
    # 8) her platform tek basina
    PL=["Netflix","Prime Video","Disney+","HBO Max","TV+","MUBI","TOD","YouTube Premium"]
    for pl in PL:
        for mod in ("kararsiz",0,3,4):
            pg=yeni(b,st=None)
            pg.click("#plb");pg.wait_for_selector("#ucb")
            pg.evaluate("(n)=>[...document.querySelectorAll('.pfs .chip')].find(x=>x.innerText.trim()===n).click()",pl);pg.wait_for_timeout(200);kapat(pg)
            if mod=="kararsiz":pg.click("#kararsiz");kart=sonuc(pg,pl+"/kararsiz",1)
            else:
                pg.evaluate(f"document.querySelectorAll('#moods .mood')[{mod}].click()");pg.wait_for_timeout(300);pg.evaluate("document.querySelectorAll('#kim button, #kim .chip')[0].click()");pg.click("#go");kart=sonuc(pg,pl+"/"+moods[mod])
            not_("SONUC PLAT",pl,mod,[x["t"] for x in kart])
            if kart and mod in (0,"kararsiz"):
                d=detay_ac(pg,0,pl+" detay")
                if d and pl not in d["txt"] and not (pl=="YouTube Premium" and "YouTube" in d["txt"]):not_("HATA secili platform detayda yok",pl,d["ad"],d["pl"][:80])
            pg.close()
    # 9) ucretsiz x kararsiz ve her ruh hali
    for mod in ("kararsiz",0,1,2,3,4):
        pg=yeni(b);pg.click("#plb");pg.wait_for_selector("#ucb");pg.click("#ucb");pg.wait_for_timeout(200);kapat(pg)
        if mod=="kararsiz":pg.click("#kararsiz");kart=sonuc(pg,"ucretsiz/kararsiz",1)
        else:
            pg.evaluate(f"document.querySelectorAll('#moods .mood')[{mod}].click()");pg.wait_for_timeout(300);pg.evaluate("document.querySelectorAll('#kim button, #kim .chip')[3].click()");pg.click("#go");kart=sonuc(pg,"ucretsiz/aile/"+moods[mod])
        not_("SONUC UC",mod,[x["t"] for x in kart]);pg.close()
    b.close()
open(f"{OUT}/rapor.txt","w").write("\n".join(R))
