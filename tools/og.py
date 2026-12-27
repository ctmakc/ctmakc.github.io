#!/usr/bin/env python3
"""Link preview pictures 1200x630 for the reference pages and this page: assets/og/<page>[-ru|-uk].png, assets/og/home.png, assets/logo.png.
Titles come from the live H1 text below. Needs Playwright: python3 tools/og.py"""
import base64, html, io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/og"; OUT.mkdir(exist_ok=True)
PAGES = {
 "home": ("Free business guides and open reference tables", "15 books and 9 reference pages"),
 "company-structure-tax-tables": ("International company structures", "Tax and setup tables by business type"),
 "company-structure-tax-tables-ru": ("Международная компания под тип бизнеса", "Таблицы налогов и требований"),
 "company-structure-tax-tables-uk": ("Міжнародна компанія під тип бізнесу", "Таблиці податків і вимог"),
 "corporate-kyc-kyb-checklist": ("Corporate KYC and KYB checklist", "For a foreign company"),
 "corporate-kyc-kyb-checklist-ru": ("Чек-лист KYC и KYB", "Для иностранной компании"),
 "corporate-kyc-kyb-checklist-uk": ("Чек-лист KYC і KYB", "Для іноземної компанії"),
 "offshore-jurisdiction-comparisons": ("Offshore jurisdiction comparisons", "10 head-to-head tables"),
 "offshore-jurisdiction-comparisons-ru": ("Сравнение оффшорных юрисдикций", "10 парных таблиц"),
 "offshore-jurisdiction-comparisons-uk": ("Порівняння офшорних юрисдикцій", "10 парних таблиць"),
 "offshore-company-compliance-calendar": ("Календарь ежегодной отчётности компаний", "Сборы, отчёты и штрафы по юрисдикциям"),
 "crypto-paper-desk-record": ("Crypto paper desk record", "Closed strategies and funding carry figures, CSV"),
 "small-business-website-checklist-canada": ("Small-business website checklist for Canada", "Cost drivers, site moves and launch-day checks"),
}
f = lambda n: "data:font/woff2;base64," + base64.b64encode((ROOT / "assets/fonts" / n).read_bytes()).decode()
CSS = f"""@font-face{{font-family:B;src:url({f('barlow-semibold.woff2')})}}*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;background:#F2F8F7;color:#1B1F1E;font-family:B,"Noto Sans","Liberation Sans",sans-serif;font-weight:600;padding:70px 80px;display:flex;flex-direction:column}}
h1{{font-size:88px;line-height:1.04;letter-spacing:-.015em;text-wrap:balance;max-width:1040px}}:lang(ru) h1,:lang(uk) h1{{font-size:70px;line-height:1.12}}
p{{font-size:38px;line-height:1.3;color:#56605D;margin-top:26px;font-weight:500}}div{{margin-top:auto;display:flex;align-items:center;gap:18px;font-size:32px}}svg{{width:64px;height:64px}}"""
svg = (ROOT / "favicon.svg").read_text()
with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1200, "height": 630})
    for n, (t, d) in PAGES.items():
        lang = n[-2:] if n[-3:] in ("-ru", "-uk") else "ru" if "calendar" in n else "en"
        page.set_content(f'<!doctype html><html lang="{lang}"><meta charset=utf-8><style>{CSS}</style><h1>{html.escape(t)}</h1><p>{html.escape(d)}</p><div>{svg}Innova Publishing</div>')
        page.evaluate("document.fonts.ready")
        Image.open(io.BytesIO(page.screenshot())).convert("P", palette=Image.ADAPTIVE, colors=128).save(OUT / f"{n}.png", optimize=True)
    page.set_viewport_size({"width": 512, "height": 512})
    page.set_content(f"<style>*{{margin:0}}body{{background:#fff}}svg{{width:432px;height:432px;margin:40px}}</style>{svg}")
    page.screenshot(path=ROOT / "assets/logo.png")
