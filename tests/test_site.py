#!/usr/bin/env python3
"""
Testes automatizados do site Torres.
Uso:  pip install playwright && playwright install chromium
      python3 tests/test_site.py            (a partir da raiz do projeto)
Opcional: --shots para salvar capturas de tela em tests/screenshots/
"""
import http.server, pathlib, re, socketserver, sys, threading
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "sobre.html", "cardapio.html", "ceia-de-natal.html",
         "promocoes.html", "contato.html", "politica-de-privacidade.html", "404.html"]
VIEWPORTS = {"mobile": (375, 812), "tablet": (768, 1024), "desktop": (1366, 900)}
SHOTS = "--shots" in sys.argv
falhas, total = [], 0

def check(cond, msg):
    global total
    total += 1
    if not cond:
        falhas.append(msg)

# ---------- 1. Testes estáticos (HTML) ----------
class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.links, self.imgs, self.h1, self.ids = [], [], 0, []
        self.title = False; self.meta_desc = False; self.viewport = False; self.lang = None
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "html": self.lang = a.get("lang")
        if tag in ("a", "link") and a.get("href"): self.links.append(a["href"])
        if tag in ("img", "script") and a.get("src"): self.links.append(a["src"])
        if tag == "img": self.imgs.append(a)
        if tag == "h1": self.h1 += 1
        if tag == "title": self.title = True
        if tag == "meta" and a.get("name") == "description": self.meta_desc = True
        if tag == "meta" and a.get("name") == "viewport": self.viewport = True
        if "id" in a: self.ids.append(a["id"])

for pg in PAGES:
    p = P(); p.feed((ROOT / pg).read_text(encoding="utf-8"))
    check(p.lang == "pt-BR", f"{pg}: lang pt-BR ausente")
    check(p.title and p.meta_desc and p.viewport, f"{pg}: title/description/viewport ausente")
    check(p.h1 == 1, f"{pg}: deveria ter exatamente 1 <h1> (tem {p.h1})")
    check(len(p.ids) == len(set(p.ids)), f"{pg}: ids duplicados")
    for img in p.imgs:
        check("alt" in img, f"{pg}: imagem sem alt ({img.get('src')})")
    for href in p.links:
        if re.match(r"^(https?:|mailto:|tel:|#)", href): continue
        alvo = href.split("#")[0].split("?")[0]
        if alvo: check((ROOT / alvo).exists(), f"{pg}: link quebrado -> {href}")
    for href in p.links:
        if "#" in href and not href.startswith("http"):
            arq, ancora = href.split("#", 1)
            arq = arq.split("?")[0] or pg
            if ancora:
                q = P(); q.feed((ROOT / arq).read_text(encoding="utf-8"))
                check(ancora in q.ids, f"{pg}: âncora inexistente -> {href}")

# ---------- 2. Testes no navegador ----------
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=str(ROOT), **k)
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), H)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{port}"
if SHOTS: (ROOT / "tests/screenshots").mkdir(exist_ok=True)

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for nome, (w, h) in VIEWPORTS.items():
        ctx = br.new_context(viewport={"width": w, "height": h})
        page = ctx.new_page()
        erros = []
        page.on("pageerror", lambda e: erros.append(str(e)))
        # Bloqueia recursos externos (fontes, mapa) para o teste ser offline e rápido
        page.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda r: r.abort())
        for pg in PAGES:
            erros.clear()
            page.goto(f"{BASE}/{pg}", wait_until="load")
            page.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'))")
            sw = page.evaluate("document.documentElement.scrollWidth")
            check(sw <= w, f"[{nome}] {pg}: rolagem horizontal ({sw}px > {w}px)")
            check(not erros, f"[{nome}] {pg}: erro de JavaScript {erros}")
            quebradas = page.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&!i.loading.includes('lazy')).map(i=>i.src)")
            check(not quebradas, f"[{nome}] {pg}: imagens não carregaram {quebradas}")
            pequenos = page.evaluate("""[...document.querySelectorAll('.btn, .menu-toggle, .whats-float')]
                .filter(e=>e.offsetParent!==null).filter(e=>{const r=e.getBoundingClientRect();return r.height<44})
                .map(e=>e.textContent.trim().slice(0,30))""")
            check(not pequenos, f"[{nome}] {pg}: alvos de toque < 44px {pequenos}")
            if SHOTS:
                page.wait_for_timeout(700)
                page.screenshot(path=str(ROOT / f"tests/screenshots/{nome}-{pg.replace('.html','')}.png"), full_page=True)

        # Menu mobile
        page.goto(f"{BASE}/index.html")
        if nome == "mobile":
            t = page.locator(".menu-toggle")
            check(t.is_visible(), "[mobile] botão de menu deveria aparecer")
            check(not page.locator("#nav a[href='sobre.html']").is_visible(), "[mobile] menu deveria iniciar fechado")
            t.click(); page.wait_for_timeout(400)
            check(page.locator("#nav a[href='sobre.html']").is_visible(), "[mobile] menu não abriu")
            check(t.get_attribute("aria-expanded") == "true", "[mobile] aria-expanded não atualizou")
            page.keyboard.press("Escape"); page.wait_for_timeout(400)
            check(t.get_attribute("aria-expanded") == "false", "[mobile] Esc não fechou o menu")
        else:
            check(not page.locator(".menu-toggle").is_visible() or w < 920, f"[{nome}] menu hambúrguer não deveria aparecer")

        # Contagem regressiva
        page.goto(f"{BASE}/ceia-de-natal.html")
        check(page.locator("[data-countdown]").inner_text().strip() != "", f"[{nome}] contagem regressiva vazia")

        # Formulário
        if nome in ("mobile", "desktop"):
            page.goto(f"{BASE}/contato.html?assunto=ceia")
            check(page.locator("#assunto").input_value() == "ceia", f"[{nome}] ?assunto=ceia não pré-selecionou")
            aberto = []
            page.evaluate("window.open = (u)=>{window.__aberto=u}")
            page.click("button[type=submit]")
            check(page.locator(".field.is-invalid").count() >= 2, f"[{nome}] form vazio deveria mostrar erros")
            check("is-error" in page.locator("#form-status").get_attribute("class"), f"[{nome}] status de erro ausente")
            page.fill("#nome", "Maria Teste")
            page.fill("#telefone", "11987654321")
            check(page.locator("#telefone").input_value() == "(11) 98765-4321", f"[{nome}] máscara de telefone falhou")
            page.fill("#email", "email-invalido")
            page.check("#consentimento")
            page.click("button[type=submit]")
            check(page.locator("#email").get_attribute("aria-invalid") == "true", f"[{nome}] e-mail inválido aceito")
            page.fill("#email", "maria@exemplo.com")
            page.fill("#pessoas", "6")
            page.fill("#mensagem", "Mesa perto do palco")
            page.click("button[type=submit]")
            url = page.evaluate("window.__aberto || ''")
            check(url.startswith("https://wa.me/5511925866627?text="), f"[{nome}] não gerou link do WhatsApp ({url})")
            check("Maria%20Teste" in url and "Ceia%20de%20Natal" in url, f"[{nome}] mensagem do WhatsApp incompleta")
            check("is-ok" in page.locator("#form-status").get_attribute("class"), f"[{nome}] status de sucesso ausente")
            # Honeypot
            page.goto(f"{BASE}/contato.html")
            page.evaluate("window.open = (u)=>{window.__aberto=u}")
            page.fill("#nome", "Robo Spam"); page.fill("#telefone", "11987654321")
            page.select_option("#assunto", "outro"); page.check("#consentimento")
            page.evaluate("document.getElementById('site').value='http://spam'")
            page.click("button[type=submit]")
            check(not page.evaluate("window.__aberto"), f"[{nome}] honeypot não bloqueou robô")
        ctx.close()
    br.close()
srv.shutdown()

print(f"\n{total - len(falhas)}/{total} verificações passaram.")
for f in falhas: print("  ✗", f)
sys.exit(1 if falhas else 0)
