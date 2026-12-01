# Filmoda reklam v4 icin gercek uygulama ekranlari + vurgulanacak ogelerin konumlari (tek seferlik).
import functools, http.server, os, socketserver, threading, json
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 8196), functools.partial(Q, directory="."))
threading.Thread(target=srv.serve_forever, daemon=True).start()
OUT = "ai/sahne3"; os.makedirs(OUT, exist_ok=True); KUTU = {}
def bekle_img(pg, sel, n=2):
    try: pg.wait_for_function("([s,n])=>{const a=[...document.querySelectorAll(s)];return a.length>=n&&a.slice(0,6).every(i=>i.complete&&i.naturalWidth>0)}", arg=[sel,n], timeout=40000)
    except Exception as e: print("img bekleme", sel, e, flush=True)
    pg.wait_for_timeout(800)
def snap(pg, n, sels=()):
    pg.screenshot(path=f"{OUT}/{n}.png"); k = {}
    for s in sels:
        r = pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height]}", s)
        if r: k[s] = [round(v*3) for v in r]
    KUTU[n] = k; print("ok", n, k, flush=True)
def sheet_kaydir(pg, sel, ust=120):
    pg.evaluate("([s,u])=>{const sh=document.getElementById('sheet'),e=sh.querySelector(s);if(e)sh.scrollTo({top:e.getBoundingClientRect().top-sh.getBoundingClientRect().top+sh.scrollTop-u,behavior:'instant'})}", [sel, ust]); pg.wait_for_timeout(600)
with sync_playwright() as p:
    b = p.chromium.launch()
    c = b.new_context(viewport={"width": 360, "height": 640}, device_scale_factor=3, is_mobile=True, has_touch=True, locale="tr-TR")
    c.grant_permissions(["clipboard-read","clipboard-write"])
    pg = c.new_page(); pg.add_init_script("localStorage.setItem('filmoda_intro','1');localStorage.setItem('filmoda_yenilik','1.4');sessionStorage.setItem('filmoda_acilis','1');")
    pg.goto("http://127.0.0.1:8196/index.html"); pg.wait_for_selector("#moods .mood", timeout=20000); pg.wait_for_timeout(1200)
    pg.evaluate("var k=document.getElementById('bayk');if(k&&!document.getElementById('bay').classList.contains('hide'))k.click()")
    snap(pg, "ana", ["#moods .mood:nth-child(2)"])
    pg.evaluate("document.querySelectorAll('#moods .mood')[1].click()"); pg.wait_for_timeout(500)
    pg.evaluate("document.querySelectorAll('#sure button, #sure .chip')[1].click()"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelectorAll('#kim button, #kim .chip')[1].click()"); pg.wait_for_timeout(500)
    pg.evaluate("var e=document.getElementById('sure').previousElementSibling;window.scrollTo(0,e.getBoundingClientRect().top+window.scrollY-24)"); pg.wait_for_timeout(500)
    snap(pg, "secim", ["#sure", "#kim", "#go"])
    pg.click("#go"); pg.wait_for_selector("#rail .card", timeout=40000); bekle_img(pg, "#rail .card img", 3)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    snap(pg, "sonuc")
    for i in range(3):
        pg.evaluate(f"document.querySelectorAll('#rail .card')[{i}].scrollIntoView({{inline:'center',block:'nearest',behavior:'instant'}})"); pg.wait_for_timeout(500)
        pg.locator("#rail .card").nth(i).screenshot(path=f"{OUT}/kart{i+1}.png")
    pg.evaluate("document.querySelectorAll('#rail .card')[0].scrollIntoView({inline:'center',block:'nearest',behavior:'instant'})"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelectorAll('#rail .card')[0].click()"); pg.wait_for_selector("#ad", timeout=40000); pg.wait_for_timeout(1800)
    snap(pg, "detay", ["#bit", "#fad"])
    sheet_kaydir(pg, ".plk", 150); snap(pg, "detay2", [".plk", "#fr", "#bit"])
    pg.evaluate("document.getElementById('ad').click()"); pg.wait_for_timeout(400)
    pg.evaluate("document.getElementById('cl').click()"); pg.wait_for_timeout(700)
    # ucretsiz
    pg.evaluate("window.scrollTo(0,0)"); pg.click("#plb"); pg.wait_for_selector("#ucb"); pg.wait_for_timeout(700)
    snap(pg, "plat0", ["#ucb"])
    pg.click("#ucb"); pg.wait_for_timeout(700); snap(pg, "plat_uc", ["#ucb"])
    pg.evaluate("document.getElementById('cl').click()"); pg.wait_for_timeout(800)
    pg.evaluate("document.getElementById('again').click()"); pg.wait_for_timeout(1500)
    pg.wait_for_selector("#rail .card", timeout=40000); bekle_img(pg, "#rail .card img", 3)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(400)
    snap(pg, "sonuc_uc")
    for i in range(3):
        pg.evaluate(f"document.querySelectorAll('#rail .card')[{i}].scrollIntoView({{inline:'center',block:'nearest',behavior:'instant'}})"); pg.wait_for_timeout(500)
        pg.locator("#rail .card").nth(i).screenshot(path=f"{OUT}/ucart{i+1}.png")
    pg.evaluate("document.querySelectorAll('#rail .card')[0].scrollIntoView({inline:'center',block:'nearest',behavior:'instant'})"); pg.wait_for_timeout(300)
    pg.evaluate("document.querySelectorAll('#rail .card')[0].click()"); pg.wait_for_selector("#ad", timeout=40000); pg.wait_for_timeout(1800)
    snap(pg, "detay_yt0", ["#fad"])
    sheet_kaydir(pg, ".plk", 150); snap(pg, "detay_yt", ["#ytl", "#ad", "#pa", ".plk"])
    pg.evaluate("document.getElementById('ad').click()"); pg.wait_for_timeout(500); snap(pg, "detay_yt2", ["#ytl", "#ad", "#pa"])
    pg.evaluate("document.getElementById('iz').click()"); pg.wait_for_timeout(700)
    sheet_kaydir(pg, "#rb", 260); snap(pg, "begen0", ["#rb", "#rn", "#iz"])
    pg.evaluate("document.getElementById('rb').click()"); pg.wait_for_timeout(500); snap(pg, "begen", ["#rb", "#rn", "#iz"])
    pg.evaluate("document.getElementById('cl').click()"); pg.wait_for_timeout(700)
    pg.click("#n-liste"); pg.wait_for_timeout(900); pg.evaluate("document.getElementById('t-izlenecek').click()"); pg.wait_for_timeout(600)
    bekle_img(pg, "#liste img", 1); snap(pg, "liste", ["#liste"])
    json.dump(KUTU, open(f"{OUT}/kutu.json","w"), indent=1)
    b.close()
