#!/usr/bin/env python3
"""Builds index.html, 404.html, sitemap.xml and robots.txt from the two lists below. Run: python3 tools/build.py"""
import html, json, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
HOST = "https://ctmakc.github.io"
BOOKS_BASE = "/innova-publishing/"
# folder, cover, title, what it covers (from the book's own subtitle)
BOOKS = [
 ("starting-a-business-in-canada-from-idea-to-first-contract","guide-04-canada-biz-en","Starting a Business in Canada","Federal and provincial levels, the CRA, GST/HST and a bank account"),
 ("grants-for-tech-startups","guide-07-grants-en","Grants for Tech Startups","SR&ED, IRAP and other funding that takes no equity"),
 ("how-to-get-a-duns-number","guide-01-duns-en","How to Get a DUNS Number","D-U-N-S registration for companies in the US, EU, UK and Ukraine"),
 ("business-credit-score-from-zero-to-paydex-80","guide-02-business-credit-en","Business Credit Score","Building a company’s credit history from zero to Paydex 80"),
 ("sam-gov-and-us-government-contracts","guide-03-samgov-en","SAM.gov and US Government Contracts","How a small business works with federal tenders"),
 ("trademarks-uspto-cipo-and-the-madrid-protocol","guide-11-trademark-en","Trademarks: USPTO, CIPO, Madrid","Registering a trademark yourself and protecting a brand"),
 ("immigration-through-business","guide-08-immigration-en","Immigration Through Business","Canada, New Zealand and Europe: residence through a company"),
 ("portugal-nhr-tech-visa-and-life-under-the-atlantic-sun","guide-13-portugal-en","Portugal: Tax Regime and Tech Visa","EU residency, the preferential tax regime and citizenship"),
 ("the-uae-and-dubai-zero-taxes-free-zones-and-life-as-an-entrepreneur","guide-12-uae-en","The UAE and Dubai","Business registration, free zones, residency and banking"),
 ("digital-nomad-taxes-banks-jurisdictions","guide-10-digital-nomad-en","Digital Nomad 2027","Taxes, banks and jurisdictions for remote work"),
 ("ai-agents-for-small-business","guide-05-ai-agents-en","AI Agents for Small Business","n8n, Claude and Make.com without a programmer"),
 ("seo-and-geo-2027","guide-06-seo-geo-en","SEO and GEO 2027","Customers from Google and AI assistants without an ad budget"),
 ("pagespeed-insights","guide-32-pagespeed-insights-en","PageSpeed Insights","Reading LCP, INP and CLS, and what to fix first"),
 ("apple-developer-account-from-duns-to-the-app-store","guide-09-apple-dev-en","Apple Developer Account","From a DUNS number to a published app"),
 ("the-creator-beyond-obedience","tvorez-en","The Creator — Beyond Obedience","A philosophical essay on conscience and freedom"),
]
REFS = [
 ("Money services businesses in Canada", [
  ("canada-msb-registration-status","MSB registration status, December 2026","The pause on new registrations since December 7, with official sources"),
  ("canadian-msb-new-registration-vs-purchase","New MSB registration or buying a registered one","What changed for founders after December 7, 2026"),
  ("canadian-msb-share-purchase-registration","Share purchase of a Canadian MSB","Why the FINTRAC registration stays with the corporation"),
 ]),
 ("Companies abroad", [
  ("company-structure-tax-tables","International company structures","Tax and setup tables by business type"),
  ("offshore-jurisdiction-comparisons","Offshore jurisdiction comparisons","Ten head-to-head tables, from BVI and Belize to the UAE"),
  ("corporate-kyc-kyb-checklist","Corporate KYC and KYB checklist","Documents and steps of a bank review for a foreign company"),
  ("offshore-company-compliance-calendar","Annual company compliance calendar","Yearly fees, filings and penalties by jurisdiction. In Russian"),
 ]),
 ("Websites and data", [
  ("small-business-website-checklist-canada","Small-business website checklist for Canada","Cost drivers, moving an old site and launch-day checks"),
  ("crypto-paper-desk-record","Crypto paper desk record","Closed paper strategies and funding carry figures as CSV"),
 ]),
]
HERO = ["guide-08-immigration-en","guide-04-canada-biz-en","guide-12-uae-en","guide-13-portugal-en","guide-10-digital-nomad-en"]
e = html.escape
TITLE = "Free Business Guides and Open Tables · Innova Publishing"
DESC = f"{len(BOOKS)} free books and {sum(len(g[1]) for g in REFS)} open reference pages on starting a company, taxes, grants, MSB registration in Canada, banking checks and websites."

CSS = """
@font-face{font-family:"Atkinson Hyperlegible";src:url("/assets/fonts/atkinson-regular.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Atkinson Hyperlegible";src:url("/assets/fonts/atkinson-bold.woff2") format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Barlow Semi Condensed";src:url("/assets/fonts/barlow-medium.woff2") format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:"Barlow Semi Condensed";src:url("/assets/fonts/barlow-semibold.woff2") format("woff2");font-weight:600;font-display:swap}
:root{--arrival-stock:#F2F8F7;--deep-ink:#1B1F1E;--quiet-ink:#56605D;--tide-mark:#00D2B4;--document-rule:#CFD9D6;--link-ink:#136657;--out:cubic-bezier(.16,1,.3,1)}
*{box-sizing:border-box;margin:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{background:var(--arrival-stock);color:var(--deep-ink);font:400 17px/1.5 "Atkinson Hyperlegible",Verdana,sans-serif}
.w{max-width:1160px;margin:0 auto;padding:0 20px}
a{color:var(--link-ink);text-underline-offset:4px}
a:focus-visible{outline:3px solid var(--link-ink);outline-offset:4px}
h1,h2,h3,.mast,.go{font-family:"Barlow Semi Condensed","Arial Narrow",sans-serif}
.mast{display:flex;justify-content:space-between;align-items:center;min-height:64px;font-size:19px;font-weight:600}
.mast a{color:var(--deep-ink);text-decoration:none;display:inline-flex;align-items:center;min-height:44px}
.mast nav{display:flex;gap:22px;font-weight:500;font-size:17px}
.mast nav a:hover{color:var(--link-ink);text-decoration:underline}
.hero{display:grid;grid-template-columns:minmax(0,1fr);gap:26px;padding:14px 0 44px;overflow:hidden}
h1{font-weight:600;font-size:clamp(36px,5.2vw,64px);line-height:1.03;letter-spacing:-.015em;text-wrap:balance}
.lead{margin-top:16px;max-width:46ch;color:var(--quiet-ink);font-size:18px}
.go{display:inline-flex;align-items:center;min-height:52px;margin-top:22px;padding:0 24px;background:var(--tide-mark);color:var(--deep-ink);font-weight:600;font-size:20px;text-decoration:none;transition:background-color .2s}
.go:hover{background:#19dcc1}
.fan{display:flex;padding-left:2px}
.fan a{flex:0 0 34%;margin-right:-17.5%;box-shadow:-6px 0 18px rgba(15,30,27,.24);animation:deal .8s var(--out) both;animation-delay:calc(var(--i)*70ms);transition:translate .35s var(--out)}
.fan a:last-child{margin-right:0}
.fan img{display:block;width:100%;height:auto}
.fan a:hover,.fan a:focus-visible{translate:0 -10px}
@keyframes deal{from{transform:translateX(calc(var(--i)*-46%))}}
section{padding:0 0 44px}section:last-child{padding-bottom:16px}
h2{font-weight:600;font-size:clamp(27px,3vw,38px);line-height:1.1;margin-bottom:14px}
h3{font-weight:600;font-size:22px;line-height:1.2;margin-bottom:6px}
ul{list-style:none;padding:0}
.books{border-top:1px solid var(--document-rule)}
.books a{display:grid;grid-template-columns:44px 1fr;gap:16px;align-items:center;height:100%;padding:12px 0;border-bottom:1px solid var(--document-rule);color:inherit;text-decoration:none}
.books img{display:block;width:44px;height:66px;object-fit:cover;object-position:top;transition:transform .3s var(--out)}
.books b,.refs b{display:block;font:600 20px/1.2 "Barlow Semi Condensed","Arial Narrow",sans-serif}
.books a:hover b{color:var(--link-ink);text-decoration:underline;text-underline-offset:4px}
.books a:hover img{transform:translateX(6px)}
.books span span,.refs span{display:block;color:var(--quiet-ink);font-size:16px;line-height:1.4;margin-top:3px}
.group{padding:20px 0 8px;border-top:1px solid var(--document-rule)}
.refs a{display:block;padding:10px 0;text-decoration:none}
.refs a:hover b{text-decoration:underline;text-underline-offset:4px}
footer{border-top:1px solid var(--document-rule);padding:8px 0 20px;color:var(--quiet-ink);font-size:16px}
footer .w{display:flex;flex-wrap:wrap;gap:4px 24px}
footer a{display:inline-flex;align-items:center;min-height:44px}
.bar{display:none}
@media(max-width:819px){.bar{display:block;position:fixed;z-index:20;left:0;right:0;bottom:0;padding:6px 20px max(6px,env(safe-area-inset-bottom));background:var(--arrival-stock);border-top:1px solid var(--document-rule);transform:translateY(105%);visibility:hidden;transition:transform .3s var(--out),visibility .3s}
.bar.on{transform:none;visibility:visible}.bar a{display:flex;justify-content:center;margin:0;min-height:48px}footer{padding-bottom:58px}}
@media(min-width:820px){.hero{grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:56px;align-items:center;padding:34px 0 72px}.fan a{flex-basis:36%;margin-right:-20%}
.books{display:grid;grid-template-columns:1fr 1fr;column-gap:56px}section{padding-bottom:68px}
.group{display:grid;grid-template-columns:4fr 8fr;gap:24px}.group h3{padding-top:10px;font-size:24px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
"""
def head(title, desc, extra):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{extra}<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preload" href="/assets/fonts/barlow-semibold.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
"""
cover = {b[1]: b for b in BOOKS}
fan = "".join(f'<a href="{BOOKS_BASE}{cover[c][0]}/" style="--i:{i}"><img src="/assets/covers/{c}.webp" width="400" height="600" alt="Cover: {e(cover[c][2])}"{" fetchpriority=high" if i==0 else ""}></a>' for i, c in enumerate(HERO))
books = "".join(f'<li><a href="{BOOKS_BASE}{s}/"><img src="/assets/covers/{c}.webp" width="44" height="66" alt="" loading="lazy"><span><b>{e(t)}</b><span>{e(d)}</span></span></a></li>\n' for s, c, t, d in BOOKS)
refs = "".join(f'<div class="group"><h3>{e(g)}</h3><ul class="refs">' + "".join(f'<li><a href="/{s}/"><b>{e(t)}</b><span>{e(d)}</span></a></li>' for s, t, d in items) + "</ul></div>\n" for g, items in REFS)
ORG = {"@type":"Organization","@id":HOST+"/#organization","name":"Innova Publishing","url":HOST+"/","logo":HOST+"/assets/logo.png",
       "sameAs":["https://github.com/ctmakc","https://t.me/innovapublishing"]}
SITE = {"@type":"WebSite","@id":HOST+"/#website","name":"Innova Publishing","url":HOST+"/","inLanguage":"en","publisher":{"@id":HOST+"/#organization"}}
page_ld = {"@type":"CollectionPage","isPartOf":{"@id":HOST+"/#website"},"name":"Free business guides and open reference tables","url":HOST+"/","description":DESC,"inLanguage":"en",
      "mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"url":u} for i,(n,u) in enumerate(
        [(t,f"{HOST}{BOOKS_BASE}{s}/") for s,_,t,_ in BOOKS]+[(t,f"{HOST}/{s}/") for _,g in REFS for s,t,_ in g])]}}
ld = {"@context":"https://schema.org","@graph":[ORG, SITE, page_ld]}
extra = f"""<link rel="canonical" href="{HOST}/">
<meta property="og:type" content="website">
<meta property="og:url" content="{HOST}/">
<meta property="og:title" content="{e(TITLE)}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:site_name" content="Innova Publishing">
<meta property="og:image" content="{HOST}/assets/og/home.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Free business guides and open reference tables, Innova Publishing">
<meta name="twitter:card" content="summary_large_image">
"""
page = head(TITLE, DESC, extra) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="stylesheet" href="{BOOKS_BASE}assets/site.css">
<script defer src="{BOOKS_BASE}assets/site.js"></script>
</head>
<body>
<header class="w mast"><a href="/">Innova Publishing</a><nav aria-label="Sections"><a href="#books">Books</a><a href="#tables">Tables</a></nav></header>
<main class="w">
<div class="hero"><div><h1>Free business guides and open reference tables</h1>
<p class="lead">{len(BOOKS)} books in EPUB and PDF, and {sum(len(g[1]) for g in REFS)} reference pages on companies, taxes, licences and websites.</p>
<a class="go" href="{BOOKS_BASE}">Open the book catalog</a></div>
<div class="fan">{fan}</div></div>
<section id="books"><h2>Books</h2><ul class="books">
{books}</ul></section>
<section id="tables"><h2>Reference pages and tables</h2>
{refs}</section>
</main>
<footer><div class="w"><a href="{BOOKS_BASE}author/">About the author</a><a href="https://github.com/ctmakc">Files on GitHub</a><a href="{BOOKS_BASE}privacy/">Privacy</a></div></footer>
<div class="bar"><a class="go" href="{BOOKS_BASE}">Open the book catalog</a></div>
<script>(()=>{{const b=document.querySelector('.bar'),f=()=>b.classList.toggle('on',scrollY>innerHeight*.7);addEventListener('scroll',f,{{passive:true}});f()}})()</script>
</body>
</html>
"""
(ROOT/"index.html").write_text(page)
(ROOT/"404.html").write_text(head("Page not found · Innova Publishing","This address has no page.",'<meta name="robots" content="noindex">\n') + f"""</head>
<body><header class="w mast"><a href="/">Innova Publishing</a></header>
<main class="w"><div class="hero"><div><h1>This address has no page</h1><p class="lead">The books and tables are all listed on the main page.</p><a class="go" href="/">See the full list</a></div><div class="fan">{fan}</div></div></main></body></html>
""")
# reference pages that also have /ru/ and /uk/ versions
LANGS = ("company-structure-tax-tables", "offshore-jurisdiction-comparisons", "corporate-kyc-kyb-checklist")
urls = [HOST+"/"] + [f"{HOST}/{s}/{l}" for _, g in REFS for s, _, _ in g for l in (("", "ru/", "uk/") if s in LANGS else ("",))]
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {HOST}/sitemap.xml\nSitemap: {HOST}{BOOKS_BASE}sitemap.xml\n")

# llms.txt: the same two lists as plain text for AI readers
(ROOT/"llms.txt").write_text("# Innova Publishing\n\n> " + DESC + "\n\n## Books\n\n"
    + "".join(f"- [{t}]({HOST}{BOOKS_BASE}{b}/): {d}\n" for b, _, t, d in BOOKS)
    + "".join(f"\n## {g}\n\n" + "".join(f"- [{t}]({HOST}/{r}/): {d}\n" for r, t, d in rows) for g, rows in REFS)
    + f"\n## About\n\n- [Author]({HOST}{BOOKS_BASE}author/)\n- [Book catalog]({HOST}{BOOKS_BASE})\n", encoding="utf-8")
