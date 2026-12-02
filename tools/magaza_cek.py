# Filmoda: Play Store icin guncel GERCEK ekranlar (aksam 20:30 Istanbul saatiyle). Tek seferlik, elle tetiklenir.
import functools, http.server, os, socketserver, threading, datetime
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address=True
srv = socketserver.TCPServer(("127.0.0.1", 8201), functools.partial(Q, directory="."))
threading.Thread(target=srv.serve_forever, daemon=True).start()
OUT = "ai/magaza2"; os.makedirs(OUT, exist_ok=True)
def gorsel(pg, sel="img"):
    try: pg.wait_for_function("(s)=>[...document.querySelectorAll(s)].slice(0,12).every(i=>i.complete&&i.naturalWidth>0)", arg=sel, timeout=40000)
    except Exception as e: print("gorsel bekleme", e, flush=True)
    pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(900)
def snap(pg, n, sel="img"): gorsel(pg, sel); pg.screenshot(path=f"{OUT}/{n}.png"); print("ok", n, flush=True)
def sheet_kaydir(pg, sel, ust):
    pg.evaluate("([s,u])=>{const sh=document.getElementById('sheet'),e=sh.querySelector(s);if(e)sh.scrollTo({top:e.getBoundingClientRect().top-sh.getBoundingClientRect().top+sh.scrollTop-u,behavior:'instant'})}", [sel, ust]); pg.wait_for_timeout(700)
def yeni(b, ini=""):
    c = b.new_context(viewport={"width": 360, "height": 640}, device_scale_factor=3, is_mobile=True, has_touch=True, locale="tr-TR", timezone_id="Europe/Istanbul")
    pg = c.new_page(); pg.clock.set_system_time(datetime.datetime(2026,12,5,20,30,tzinfo=datetime.timezone(datetime.timedelta(hours=3))))
    pg.add_init_script("localStorage.setItem('filmoda_intro','1');localStorage.setItem('filmoda_yenilik','1.4');sessionStorage.setItem('filmoda_acilis','1');"+ini)
    pg.goto("http://127.0.0.1:8201/index.html"); pg.wait_for_selector("#moods .mood", timeout=20000); pg.wait_for_timeout(1200)
    pg.evaluate("var k=document.getElementById('bayk');if(k&&!document.getElementById('bay').classList.contains('hide'))k.click()")
    return pg
def sec(pg, mood, kim, sure=2):
    pg.evaluate(f"document.querySelectorAll('#moods .mood')[{mood}].click()"); pg.wait_for_timeout(300)
    pg.evaluate(f"document.querySelectorAll('#sure button, #sure .chip')[{sure}].click()"); pg.wait_for_timeout(200)
    pg.evaluate(f"document.querySelectorAll('#kim button, #kim .chip')[{kim}].click()"); pg.wait_for_timeout(300)
    pg.click("#go"); pg.wait_for_selector("#rail .card", timeout=40000); pg.wait_for_timeout(800)
    pg.evaluate("window.scrollTo(0,0)")
def kart_ac(pg, i):
    pg.evaluate(f"document.querySelectorAll('#rail .card')[{i}].click()"); pg.wait_for_selector("#ad", timeout=40000); pg.wait_for_timeout(1800)
with sync_playwright() as p:
    b = p.chromium.launch()
    # 1 ana  2 sonuc  3 detay ust  4 detay nerede izlenir  + listeye 3 film
    pg = yeni(b); snap(pg, "1-ana")
    sec(pg, 1, 1); snap(pg, "2-sonuc", "#rail img")
    for i in range(3):
        kart_ac(pg, i)
        if i == 0:
            snap(pg, "3-detay", "#sheet img")
            sheet_kaydir(pg, ".kisi", 40); snap(pg, "4-nerede", "#sheet img")
        pg.evaluate("document.getElementById('ad').click()"); pg.wait_for_timeout(300)
        if i == 0 and pg.query_selector(".kisi button[data-y='0']"):
            pg.click(".kisi button[data-y='0']"); pg.wait_for_timeout(3000); pg.evaluate("window.scrollTo(0,0)"); snap(pg, "7-oyuncu", "#sonuc img")
            pg.click(".kbar button"); pg.wait_for_timeout(1500)
        pg.evaluate("document.getElementById('cl').click()"); pg.wait_for_timeout(700)
    # 6 platformlarim + liste ozeti (Netflix ve Prime secili)
    pg.evaluate("window.scrollTo(0,0)"); pg.click("#plb"); pg.wait_for_selector("#ucb"); pg.wait_for_timeout(2500)
    for n in ("Netflix","Prime Video"): pg.evaluate("(n)=>[...document.querySelectorAll('.pfs .chip')].find(x=>x.innerText.trim()===n).click()", n)
    pg.wait_for_timeout(500); snap(pg, "6-platformlarim")
    pg.evaluate("document.getElementById('cl').click()"); pg.wait_for_timeout(600)
    pg.click("#n-liste"); pg.wait_for_timeout(1500); snap(pg, "8-listem", "#liste img")
    pg.context.close()
    # 5 ucretsiz Yesilcam: sonuc + YouTube detay
    pg = yeni(b, "localStorage.setItem('filmoda_ucretsiz','1');")
    sec(pg, 1, 1); snap(pg, "5-ucretsiz", "#rail img")
    kart_ac(pg, 0); sheet_kaydir(pg, ".plk", 120); snap(pg, "5b-youtube", "#sheet img")
    pg.context.close()
    # 9 birlikte (arkadas heyecan, sen neseli)
    pg = yeni(b); pg.goto("http://127.0.0.1:8201/index.html?b=heyecan"); pg.wait_for_selector("#moods .mood"); pg.wait_for_timeout(1000)
    pg.evaluate("document.querySelectorAll('#moods .mood')[1].click()"); pg.wait_for_timeout(300)
    pg.click("#go"); pg.wait_for_selector("#rail .card", timeout=40000); pg.wait_for_timeout(800); pg.evaluate("window.scrollTo(0,0)"); snap(pg, "9-birlikte", "#rail img")
    b.close()
