#!/usr/bin/env python3
"""Builds the site into the repo root. Run: python3 _build/build.py"""
import json, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import TOOLS, GUIDES, CHECKED
ROOT = pathlib.Path(__file__).parent.parent
LINKS = json.loads((ROOT/"_build/links.json").read_text())
SITE = "https://surefiremarketing.co.nz"; DATE = "2026-12-29"
e = html.escape
G = {g["slug"]: g for g in GUIDES}
def tool_url(t): return f"/tools/{t['slug']}/"
def guide_url(g): return f"/guides/{g['slug']}/"
def lis(x): return "".join(f"<li>{e(i)}</li>" for i in x)
def page(path, title, desc, body, ld=None, noindex=False):
    url = SITE + path
    s = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    out = f"""<!doctype html>
<html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:locale" content="en_NZ">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">{''.join(f'<link rel="icon" type="image/png" sizes="{n}x{n}" href="/assets/favicon-{n}.png">' for n in (48,96,144,192))}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;700&family=Instrument+Sans:wght@400;600&display=swap">
<link rel="stylesheet" href="/assets/site.css">{s}</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="band top"><a class="logo" href="/"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2c2 6 9 9 9 17a9 9 0 0 1-18 0c0-4 2-6 4-8 0 3 1 4 2 4 2-3 1-8 3-13z"/></svg>Surefire Marketing</a>
<nav aria-label="Main"><a href="/guides/">Guides</a><a href="/tools/">Tools</a><a href="/about/">About</a></nav></header>
<main id="main">{body}</main>
<footer class="band foot"><div><strong>Surefire Marketing</strong><p>Marketing guides and tool reviews for small businesses in New Zealand and beyond.</p></div>
<div><strong>Guides</strong>{''.join(f'<a href="{guide_url(g)}">{e(g["name"])}</a>' for g in GUIDES)}</div>
<div><strong>Site</strong><a href="/tools/">All tools</a><a href="/about/">About</a><a href="/disclosure/">How we earn money</a><a href="/privacy/">Privacy</a></div>
<p class="fine">Some links on this site are affiliate links. We may earn a commission if you buy, at no extra cost to you. © 2026 Surefire Marketing</p></footer>
</body></html>"""
    f = ROOT/"404.html" if path == "/404" else ROOT/path.strip("/")/"index.html"
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text(out)
    if not noindex: URLS.append(url)
URLS = []
def crumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}
def article(title, path):
    o = {"@type":"Organization","name":"Surefire Marketing","url":SITE+"/"}
    return {"@context":"https://schema.org","@type":"Article","headline":title,"datePublished":DATE,"dateModified":DATE,"author":o,"publisher":o,"mainEntityOfPage":SITE+path}
def rows(ts):
    return '<ul class="rows">'+"".join(f'<li><a href="{tool_url(t)}"><b>{e(t["name"])}</b><span>{e(t["line"])}</span><em>{"Not on sale when checked" if t.get("hold") else e(t["price"])}</em></a></li>' for t in ts)+"</ul>"
STREET = (ROOT/"_build/street.svg").read_text()
NOTE = '<p class="note">We earn a commission from some links. <a href="/disclosure/">How that works</a></p>'

page("/", "Surefire Marketing: Marketing Help for NZ Small Business",
 "Plain-English marketing guides and tool reviews for small businesses in New Zealand: more calls answered, more reviews, more local customers.",
 f"""<section class="hero"><div class="band"><h1>Marketing that a small business can actually keep up with</h1>
<p>Surefire Marketing is a marketing site for owners who do it themselves. We publish step-by-step guides and plain reviews of the tools that promise to help.</p>
<p class="acts"><a class="btn" href="/guides/">Read the guides</a><a class="btn alt" href="/tools/">Compare the tools</a></p></div>{STREET}</section>
<section class="band"><h2>What do you want to fix?</h2><div class="jobs five">{''.join(f'<a href="{guide_url(g)}"><h3>{e(q)}</h3><p>{e(d)}</p></a>' for q,d,g in zip(["I miss phone calls","I need more Google reviews","I need more local clients","My product is hard to explain","I want to publish an ebook","I want to sell online"],["How AI receptionists work, and what to ask before you pay.","Make a review QR code free in about five minutes.","A one-week plan for finding ten good prospects.","Use interactive video to answer each customer's question.","Seven steps from rough idea to finished file.","What dropshipping really involves in New Zealand."],GUIDES))}</div></section>
<section class="band tint"><h2>Marketing basics, in the right order</h2><p class="lead">Do these before you pay for any software. All four are free.</p>
<ol class="steps"><li><b>Be findable</b>Claim your Google Business Profile. Check your hours, phone number and photos.</li><li><b>Be reachable</b>Ring your own number at lunch and after five. Fix what a customer would hear.</li><li><b>Be trusted</b>Ask every customer for a review, and reply to each one.</li><li><b>Be remembered</b>Keep a list of customers who agreed to hear from you, and write to them when you have something useful to say.</li></ol></section>
<section class="band"><h2>Tools we've looked at</h2><p class="lead">Each review covers what the tool does, what it costs and what to ask before paying.</p>{rows(TOOLS)}</section>
<section class="band dark"><h2>How we review</h2><p class="lead">We read the vendor's sales page, price and refund terms, then point out what's missing. Unless a review says otherwise, we haven't used the product ourselves. We don't give star ratings, and we'll say so when a free option does the job.</p><p><a href="/about/">More about this site</a></p></section>""",
 [{"@context":"https://schema.org","@type":"WebSite","name":"Surefire Marketing","url":SITE+"/"}])

page("/guides/", "Marketing Guides for Small Business | Surefire Marketing", "Step-by-step marketing guides for New Zealand small businesses: phone answering, Google reviews, local leads, video, ebooks and selling online.",
 f'<article class="band"><h1>Marketing guides</h1><p class="lead">Short guides you can act on this week.</p><div class="jobs">{"".join(f"""<a href="{guide_url(g)}"><h2>{e(g["name"])}</h2><p>{e(g["line"])}</p></a>""" for g in GUIDES)}</div></article>', [crumbs([("Home","/"),("Guides","/guides/")])])
cats = list(dict.fromkeys(t["cat"] for t in TOOLS))
page("/tools/", "Marketing Tools Compared: Prices and Limits | Surefire", f"{len(TOOLS)} marketing tools for small businesses, with prices, what each one does and what to check before you buy.",
 f'<article class="band"><h1>Marketing tools</h1><p class="lead">Prices are in US dollars, as shown by each vendor on {CHECKED}.</p>{NOTE}{"".join(f"<h2>{e(c)}</h2>"+rows([t for t in TOOLS if t["cat"]==c]) for c in cats)}</article>', [crumbs([("Home","/"),("Tools","/tools/")])])
for g in GUIDES:
    p = guide_url(g)
    page(p, g["title"], g["line"]+" A plain-English guide from Surefire Marketing.",
     f'<article class="band read"><p class="crumb"><a href="/">Home</a> / <a href="/guides/">Guides</a></p><h1>{e(g["h1"])}</h1><p class="lead">{e(g["line"])}</p><p class="by">Surefire Marketing, updated {CHECKED}</p>{g["body"]}<h2>Tools for this job</h2>{NOTE}{rows([t for t in TOOLS if t["guide"]==g["slug"]])}</article>',
     [article(g["title"],p), crumbs([("Home","/"),("Guides","/guides/"),(g["name"],p)])])
for t in TOOLS:
    p = tool_url(t); l = LINKS[t["slug"]]; aff = l["affiliate"]; href = aff or l["vendor"]
    if not href.startswith("https://"): sys.exit(f"Bad link for {t['slug']}")
    btn = "" if t.get("hold") and not aff else f'<p><a class="btn" href="{e(href)}" rel="{"sponsored " if aff else ""}nofollow noopener" target="_blank">Visit {e(t["name"])}</a></p>'
    g = G[t["guide"]]; alts = [x for x in TOOLS if x["guide"]==t["guide"] and x is not t]
    page(p, t["title"], f"{t['line']} See the price, main features, limits and what to check before you buy.",
     f"""<article class="band read"><p class="crumb"><a href="/">Home</a> / <a href="/tools/">Tools</a></p><h1>{e(t["name"])} review</h1><p class="lead">{e(t["line"])}</p><p class="by">Surefire Marketing, checked {CHECKED}. Based on the vendor's published information. We haven't used it ourselves.</p>
<dl class="facts"><div><dt>Price shown</dt><dd>{e(t["price"])}</dd></div><div><dt>Refund period</dt><dd>{e(t["refund"])}</dd></div><div><dt>Best for</dt><dd>{e(t["best"])}</dd></div></dl>
<h2>Our view</h2><p>{e(t["verdict"])}</p>{btn}{NOTE if aff else ''}
<h2>What it does</h2><ul>{lis(t["does"])}</ul><h2>What we like</h2><ul class="yes">{lis(t["good"])}</ul><h2>Check before you buy</h2><ul class="ask">{lis(t["watch"])}</ul>
<h2>Learn the job first</h2><p>Our guide to <a href="{guide_url(g)}">{e(g["name"][0].lower()+g["name"][1:]) if not g["name"].startswith(("AI","Google")) else e(g["name"])}</a> covers the steps, including free options.</p>{"<h2>Alternatives</h2>"+rows(alts) if alts else ""}</article>""",
     [article(t["title"],p), crumbs([("Home","/"),("Tools","/tools/"),(t["name"],p)])])
page("/about/", "About Surefire Marketing", "What Surefire Marketing covers, how our tool reviews are written and what we don't do.",
 '<article class="band read"><h1>About this site</h1><p class="lead">Surefire Marketing helps small businesses do their own marketing.</p><p>We write guides to everyday marketing jobs and review the software sold to help with them. We write with New Zealand in mind, so we note where a tool may not suit the local market.</p><h2>How reviews are written</h2><p>We work from the vendor\'s public sales page, listed price and refund terms. If we have used a tool ourselves, the review will say so. We don\'t publish star ratings, invented testimonials or income promises.</p></article>')
page("/disclosure/", "How We Earn Money | Surefire Marketing", "Surefire Marketing earns commission from some links. Here is how it works and what it does not change.",
 '<article class="band read"><h1>How we earn money</h1><p class="lead">Some links on this site are affiliate links.</p><p>If you click one and buy, the seller may pay us a commission. You pay the same price. Many of the products we cover are sold through JVZoo or ClickBank, which track the sale.</p><h2>What it doesn\'t change</h2><p>Commission gives us a reason to want you to buy, so judge our reviews with that in mind. We list drawbacks on every review and point to free options when they do the job. Vendors don\'t see or approve reviews before they go up.</p></article>')
page("/privacy/", "Privacy | Surefire Marketing", "What information Surefire Marketing collects and what happens when you follow a link to a seller.",
 '<article class="band read"><h1>Privacy</h1><p class="lead">We don\'t ask for your details, and this site sets no advertising or analytics cookies of its own.</p><p>Our hosting and security providers, GitHub and Cloudflare, process technical data such as your IP address to deliver the site. Fonts load from Google, which receives your IP address too.</p><p>If you follow a link to a seller, that seller and its affiliate network may set cookies to record where you came from. Their own privacy policies apply.</p></article>')
page("/404", "Page not found | Surefire Marketing", "That page isn't here.", '<article class="band read"><h1>That page isn\'t here</h1><p class="lead">Try the <a href="/guides/">guides</a> or the <a href="/tools/">tool reviews</a>.</p></article>', noindex=True)
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>" for u in URLS)+"</urlset>\n")
bots = ["AhrefsBot","SemrushBot","MJ12bot","DotBot","rogerbot","serpstatbot","SISTRIX Crawler"]
(ROOT/"robots.txt").write_text("".join(f"User-agent: {b}\nDisallow: /\n\n" for b in bots)+f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print(len(URLS), "pages;", sum(1 for k,v in LINKS.items() if isinstance(v,dict) and v["affiliate"]), "affiliate links set")
