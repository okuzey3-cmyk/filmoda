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
    for k,(mood,pl) in enumerate([(1,"Netflix"),(3,"Netflix"),(2,"Prime Video")]):
        pg = yeni(b, "localStorage.setItem('filmoda_plat','[%s]');" % ("8" if pl=="Netflix" else "119"))
        sec(pg, mood, 0)
        for i in range(2):
            kart_ac(pg, i); sheet_kaydir(pg, ".kisi", 40); snap(pg, f"4-nerede-{k}{i}", "#sheet img")
            pg.evaluate("document.getElementById('cl').click()"); pg.wait_for_timeout(600)
        pg.context.close()
    b.close()
