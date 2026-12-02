# Filmoda reklam v5 + magaza v3 icin GERCEK uygulama ekranlari ve vurgulanacak ogelerin konumlari (tek seferlik).
import functools, http.server, os, socketserver, threading, json, datetime
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address=True
srv = socketserver.TCPServer(("127.0.0.1", 8197), functools.partial(Q, directory="."))
threading.Thread(target=srv.serve_forever, daemon=True).start()
OUT = "ai/sahne4"; os.makedirs(OUT, exist_ok=True); KUTU = {}
SAAT = datetime.datetime(2026,12,4,20,30,tzinfo=datetime.timezone(datetime.timedelta(hours=3)))  # Cuma aksami
RITIM = json.dumps([{"g":5,"s":1,"m":"neseli","u":"fark","k":"iki"}]*4+[{"g":5,"s":1,"m":"sakin","u":"fark","k":"iki"},{"g":2,"s":0,"m":"heyecan","u":"kisa","k":"tek"}])
def bekle_img(pg, sel, n=2):
    try: pg.wait_for_function("([s,n])=>{const a=[...document.querySelectorAll(s)];return a.length>=n&&a.slice(0,6).every(i=>i.complete&&i.naturalWidth>0)}", arg=[sel,n], timeout=40000)
    except Exception as e: print("img bekleme", sel, e, flush=True)
    pg.wait_for_timeout(900)
def snap(pg, n, sels=()):
    pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    pg.screenshot(path=f"{OUT}/{n}.png"); k = {}
    for s in sels:
        r = pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height]}", s)
        if r: k[s] = [round(v*3) for v in r]
    KUTU[n] = k; print("ok", n, k, flush=True)
def sheet_kaydir(pg, sel, ust=120):
    pg.evaluate("([s,u])=>{const sh=document.getElementById('sheet'),e=sh.querySelector(s);if(e)sh.scrollTo({top:e.getBoundingClientRect().top-sh.getBoundingClientRect().top+sh.scrollTop-u,behavior:'instant'})}", [sel, ust]); pg.wait_for_timeout(600)
def yeni(b, ek="", url="index.html", gorselsiz=False):
    c = b.new_context(viewport={"width": 360, "height": 640}, device_scale_factor=3, is_mobile=True, has_touch=True, locale="tr-TR", timezone_id="Europe/Istanbul")
    c.grant_permissions(["clipboard-read","clipboard-write"])
    pg = c.new_page(); pg.clock.set_system_time(SAAT)
    # basliksiz tarayicida YouTube "bot musun" ekrani cikiyor; oynatici yerine videonun gercek karesi (YouTube kapak gorseli) gosterilir
    def yt(r):
        import re as _re
        m=_re.search(r"/embed/([^?]+)", r.request.url); vid=m.group(1) if m else ""
        r.fulfill(status=200, content_type="text/html", body="<html><body style='margin:0;height:100vh;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 45%,#3a2430,#120b14 70%)'><svg width='64' height='64' viewBox='0 0 24 24'><circle cx='12' cy='12' r='11' fill='rgba(255,255,255,.12)'/><path d='M10 8l6 4-6 4z' fill='#fff'/></svg></body></html>")
    pg.route("**/www.youtube-nocookie.com/embed/**", yt)
    # Reklam/magaza gorsellerinde gercek kisilerin fotograflari olmasin: oneriler animasyon filmlerinden,
    # Yesilcam ekranlarinda afis/kare gosterilmez (uygulamanin kendi yazili kartlari kalir).
    def anim(r):
        import re as _re
        u=r.request.url
        if "/discover/movie" in u: u=_re.sub(r"with_genres=[^&]*","with_genres=16",u) if "with_genres=" in u else u+"&with_genres=16"
        r.continue_(url=u)
    pg.route("**/api.themoviedb.org/3/discover/**", anim)
    if gorselsiz:
        pg.route("**/image.tmdb.org/**", lambda r: r.abort())
        pg.route("**/i.ytimg.com/**", lambda r: r.abort())
        pg.add_init_script("document.addEventListener('DOMContentLoaded',function(){var st=document.createElement('style');st.textContent='.row .th{display:none}';document.head.appendChild(st)})")
    pg.add_init_script("localStorage.setItem('filmoda_ob','1');localStorage.setItem('filmoda_intro','1');localStorage.setItem('filmoda_yenilik','1.4');localStorage.setItem('filmoda_ritim',%s);"%json.dumps(RITIM)+ek)
    pg.goto("http://127.0.0.1:8197/"+url); pg.wait_for_selector("#moods .mood", state="attached", timeout=20000); pg.wait_for_timeout(4200)  # intro + Yesilcam katalogu (3 sn)
    pg.evaluate("var o=document.getElementById('intro');if(o)o.classList.add('hide');var k=document.getElementById('bayk');if(k&&!document.getElementById('bay').classList.contains('hide'))k.click()")
    pg.wait_for_timeout(500)
    return pg
def kartlar(pg, on):
    for i in range(3):
        pg.evaluate(f"document.querySelectorAll('#rail .card')[{i}].scrollIntoView({{inline:'center',block:'nearest',behavior:'instant'}})"); pg.wait_for_timeout(500)
        pg.locator("#rail .card").nth(i).screenshot(path=f"{OUT}/{on}{i+1}.png")
    pg.evaluate("document.querySelectorAll('#rail .card')[0].scrollIntoView({inline:'center',block:'nearest',behavior:'instant'})"); pg.wait_for_timeout(300)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = yeni(b, gorselsiz=True)
    pg.evaluate("document.getElementById('ykn').scrollIntoView({block:'center',behavior:'instant'})"); pg.wait_for_timeout(800)
    snap(pg, "ana_ykn", ["#ykn"])
    pg.evaluate("document.getElementById('ykn').click()"); pg.wait_for_timeout(3000)
    snap(pg, "kanal", ["#trl .trhead", "#trl .trbox", "#trl .ksonra"])
    pg.evaluate("document.getElementById('trc').click()"); pg.wait_for_timeout(700)
    pg.click("#n-ara"); pg.wait_for_timeout(500); pg.fill("#q", "1975"); pg.wait_for_timeout(3500)
    pg.evaluate("document.getElementById('q').blur()"); pg.wait_for_timeout(400)
    snap(pg, "ara1975", ["#q", "#sonuc .label"])
    pg.context.close()
    pg = yeni(b, "localStorage.setItem('filmoda_plat','[8]');")
    snap(pg, "ana", ["#tah", "#moods .mood:nth-child(2)"])
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelectorAll('#moods .mood')[1].click()"); pg.wait_for_timeout(500)
    pg.evaluate("document.querySelectorAll('#sure button, #sure .chip')[1].click()"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelectorAll('#kim button, #kim .chip')[1].click()"); pg.wait_for_timeout(500)
    pg.evaluate("var e=document.getElementById('sure').previousElementSibling;window.scrollTo(0,e.getBoundingClientRect().top+window.scrollY-24)"); pg.wait_for_timeout(500)
    snap(pg, "secim", ["#sure", "#kim", "#go"])
    pg.click("#go"); pg.wait_for_selector("#rail .card", timeout=40000); bekle_img(pg, "#rail .card img", 3)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    snap(pg, "sonuc", ["#rail .card", "#secgon"])
    kartlar(pg, "kart")
    pg.evaluate("document.getElementById('secgon').scrollIntoView({block:'center',behavior:'instant'})"); pg.wait_for_timeout(400)
    snap(pg, "sonuc_gonder", ["#secgon"])
    pg.evaluate("document.getElementById('secgon').click()"); pg.wait_for_timeout(600)
    link = pg.evaluate("navigator.clipboard.readText()").split()[-1]; print("link", link, flush=True)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelectorAll('#rail .card')[0].click()"); pg.wait_for_selector("#ad", timeout=40000); pg.wait_for_timeout(2200)
    snap(pg, "detay", ["#bit", ".meta .yas", ".konu", "#fad"])
    sheet_kaydir(pg, ".plk", 150); snap(pg, "detay2", [".plk", "#fr", "#bit"])
    pg.evaluate("document.getElementById('iz').click()"); pg.wait_for_timeout(700)
    sheet_kaydir(pg, "#rb", 260); snap(pg, "begen0", ["#rb", "#rn", "#iz"])
    pg.evaluate("document.getElementById('rb').click()"); pg.wait_for_timeout(500); snap(pg, "begen", ["#rb", "#rn", "#iz"])
    pg.evaluate("document.getElementById('cl').click()"); pg.wait_for_timeout(700)
    # ucretsiz
    pg.evaluate("window.scrollTo(0,0)"); pg.click("#plb"); pg.wait_for_selector("#ucb"); pg.wait_for_timeout(700)
    snap(pg, "plat0", ["#ucb"]); pg.click("#ucb"); pg.wait_for_timeout(700); snap(pg, "plat_uc", ["#ucb"])
    pg.evaluate("document.getElementById('cl').click()"); pg.wait_for_timeout(800)
    pg.context.close()
    # bagLantiyi acan taraf
    q = link.split("?",1)[1] if "?" in link else ""
    pg = yeni(b, "localStorage.setItem('filmoda_plat','[8]');", "index.html?"+q); pg.wait_for_selector("#rail .card", timeout=40000); bekle_img(pg, "#rail .card img", 3)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    snap(pg, "secki", ["#rtitle", "#rsub"])
    json.dump(KUTU, open(f"{OUT}/kutu.json","w"), indent=1)
    b.close()
