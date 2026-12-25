#!/usr/bin/env python3
"""Generate deterministic WordAtlas learning pages and one combined sitemap.

The original 70 SEO paths are retained from the V2 snapshot. Existing games
are not regenerated; only a small learning-hub link is appended to each
language's home footer. --check refuses drift without modifying files.
"""
import argparse
import html
import json
import posixpath
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://ceyhunsen1997-beep.github.io/WordAtlas/"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
LOCALES = ("tr","en","de","es","fr","it","pt","ru","ar","ja")
LEVELS = ("a1","a2","b1","b2","c1","c2")
SLUGS = ("daily-vocabulary","spaced-review","crossword-strategies")
PRACTICE = (("a1","a2"),("a2","b1"),("b1","b2"))
DATA = json.loads((ROOT/"scripts/seo-v3-content.json").read_text(encoding="utf-8"))
V2 = json.loads((ROOT/"scripts/seo-v2-pages.json").read_text(encoding="utf-8"))
def esc(s): return html.escape(s, quote=True)
def prefix(lang): return "" if lang == "tr" else lang+"/"
def puzzle(lang, level=""): return prefix(lang)+(level+"/" if level else "")
def learn(lang, slug=""): return prefix(lang)+"learn/"+(slug+"/" if slug else "")
def path(route): return route+"index.html"
def rel(route, target): return posixpath.relpath(target or ".", route or ".")+"/"
def a(route,target,label,attrs=""):
    return f'<a href="{esc(rel(route,target))}"{attrs}>{esc(label)}</a>'
def marked(t):
    # Keep the explicitly quoted English phrases in a left-to-right isolate,
    # particularly important in the Arabic guides.
    return re.sub(r'“([^”]+)”',lambda m:'<bdi lang="en" dir="ltr">'+m[0]+'</bdi>',esc(t))
def structured_json(o):
    return json.dumps(o,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
def make_page(lang,slug=""):
    d=DATA[lang]; route=learn(lang,slug); title=d["hub"]; desc=d["intro"]
    alternates="".join(f'<link rel="alternate" hreflang="{l}" href="{BASE+learn(l,slug)}">\n' for l in LOCALES)
    alternates+=f'<link rel="alternate" hreflang="x-default" href="{BASE+learn("en",slug)}">\n'
    switches=" ".join(a(route,learn(l,slug),DATA[l]["name"],f' lang="{l}" hreflang="{l}"'+(' aria-current="page"' if l==lang else '')) for l in LOCALES)
    if not slug:
        cards="".join(f'<li><h2>{a(route,learn(lang,s),art[0])}</h2><p>{esc(art[1])}</p></li>' for s,art in zip(SLUGS,d["articles"]))
        levels="".join(f'<li>{a(route,puzzle(lang,l),l.upper())}<span>{esc(t)}</span></li>' for l,t in zip(LEVELS,d["levelText"]))
        body=f'<h1>{esc(title)}</h1><p class="intro">{esc(desc)}</p><ul class="cards">{cards}</ul><h2>{esc(d["levels"])}</h2><ul class="levels">{levels}</ul>'
        schema={"@context":"https://schema.org","@type":"CollectionPage","name":title,"description":desc,"url":BASE+route,"inLanguage":lang}
    else:
        i=SLUGS.index(slug); title,desc,h1,p1,h2,p2,task,answer,extra=d["articles"][i]
        relevant=" ".join(a(route,puzzle(lang,l),l.upper(), ' class="practice"') for l in PRACTICE[i])
        related="".join(f'<li>{a(route,learn(lang,s),art[0])}</li>' for s,art in zip(SLUGS,d["articles"]) if s!=slug)
        body=f'<article><h1>{esc(title)}</h1><p class="intro">{esc(desc)}</p><h2>{esc(h1)}</h2><p>{marked(p1)}</p><h2>{esc(h2)}</h2><p>{marked(p2)}</p><p>{marked(extra)}</p><section class="example"><h2>{esc(d["exercise"])}</h2><p>{marked(task)}</p><details><summary>{esc(d["answer"])}</summary><p>{marked(answer)}</p></details></section><section><h2>{esc(d["play"])}</h2><div class="actions">{relevant} {a(route,learn(lang),d["levels"])}</div></section></article><aside><h2>{esc(d["guides"])}</h2><ul>{related}</ul></aside>'
        schema={"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"mainEntityOfPage":BASE+route,"inLanguage":lang,"author":{"@type":"Organization","name":"WordAtlas"},"publisher":{"@type":"Organization","name":"WordAtlas"}}
    direction="rtl" if lang=="ar" else "ltr"
    css=posixpath.relpath("learn/learning.css",route)
    return f'''<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | WordAtlas</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{BASE+route}">
{alternates}<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE+route}">
<meta property="og:type" content="{'article' if slug else 'website'}">
<meta property="og:site_name" content="WordAtlas">
<link rel="stylesheet" href="{css}">
<script type="application/ld+json">{structured_json(schema)}</script>
</head>
<body>
<header><div class="wrap top">{a(route,puzzle(lang),"WordAtlas",' class="brand"')}<nav>{a(route,learn(lang),d["guides"])} {a(route,puzzle(lang),d["play"],' class="primary"')}</nav></div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap"><nav class="languages" aria-label="Languages">{switches}</nav><p>WordAtlas · 120 puzzles · A1–C2</p></div></footer>
</body></html>
'''
def v2_urls():
    snapshot = next(x["content"] for x in V2 if x["path"]=="sitemap.xml")
    return {x.text for x in ET.fromstring(snapshot).iter(NS+"loc")}
def expected():
    assert tuple(DATA)==LOCALES and all(len(DATA[l]["articles"])==3 and len(DATA[l]["levelText"])==6 for l in LOCALES)
    old={BASE+puzzle(l,k) for l in LOCALES for k in ("",*LEVELS)}
    assert old==v2_urls() and len(old)==70
    out={path(learn(l,s)):make_page(l,s) for l in LOCALES for s in ("",*SLUGS)}
    new={BASE+k.removesuffix("index.html") for k in out}
    assert len(new)==40 and not old & new
    out["sitemap.xml"]='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc></url>\n" for u in sorted(old|new))+"</urlset>\n"
    for l in LOCALES:
        f=path(puzzle(l)); original=(ROOT/f).read_text(encoding="utf-8")
        link=' <span data-learning-link="v3">· '+a(puzzle(l),learn(l),DATA[l]["guides"])+'</span>'
        if 'data-learning-link="v3"' in original:
            assert original.count(link)==1, f"Unexpected learning link in {f}"
            result=original
        else:
            assert original.count("</footer>")==1, f
            result=original.replace("</footer>",link+"</footer>")
        out[f]=result
    return out
class Scan(HTMLParser):
    def __init__(self,s):
        super().__init__(); self.canon=[]; self.alts={}; self.hrefs=[]; self.assets=[]; self.h1=0; self.lang=None; self.direction=None; self.meta=[]
        self.feed(s)
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag=="html": self.lang=d.get("lang"); self.direction=d.get("dir")
        if tag=="h1": self.h1+=1
        if tag=="link" and d.get("rel")=="canonical": self.canon.append(d.get("href"))
        if tag=="link" and d.get("rel")=="alternate":
            assert d["hreflang"] not in self.alts
            self.alts[d["hreflang"]]=d["href"]
        if tag=="link" and d.get("rel")=="stylesheet": self.assets.append(d["href"])
        if tag=="a" and d.get("href"): self.hrefs.append(d["href"])
        if tag=="script" and d.get("src"): self.assets.append(d["src"])
        if tag=="meta" and d.get("name")=="description": self.meta.append(d.get("content"))
def check():
    out=expected()
    for f,s in out.items():
        assert (ROOT/f).is_file() and (ROOT/f).read_text(encoding="utf-8")==s, f"Generated file out of date: {f}"
    urls={x.text for x in ET.parse(ROOT/"sitemap.xml").iter(NS+"loc")}
    assert len(urls)==110 and v2_urls()<=urls
    scans={}
    titles=set()
    for url in sorted(urls):
        f=ROOT/path(url.removeprefix(BASE)); assert f.is_file(), url
        s=f.read_text(encoding="utf-8"); scan=Scan(s); scans[url]=scan
        assert scan.canon==[url], url
        assert set(scan.alts)==set(LOCALES)|{"x-default"}, url
        assert set(scan.alts.values())<=urls, url
        for asset in scan.assets:
            u=urljoin(url,asset)
            assert u.startswith(BASE) and (ROOT/urlsplit(u.removeprefix(BASE)).path).is_file(), (url,asset)
        if "/learn/" in url:
            assert scan.lang in LOCALES and scan.h1==1 and len(scan.meta)==1 and len(scan.meta[0])>=(20 if scan.lang=="ja" else 35), url
            assert scan.direction==("rtl" if scan.lang=="ar" else "ltr"), url
            for href in scan.hrefs:
                u=urljoin(url,href)
                assert u in urls, (url,href,u)
            assert any(urljoin(url,x) in v2_urls() for x in scan.hrefs), url
            title=re.search(r"<title>(.*?)</title>",s).group(1)
            assert title not in titles, title
            titles.add(title)
        else:
            assert "app.js?v=seo2" in s, url
            if url in {BASE+puzzle(l) for l in LOCALES}:
                assert any(urljoin(url,x)==BASE+learn(scan.lang) for x in scan.hrefs), url
    for url,scan in scans.items():
        for l,target in scan.alts.items():
            if l=="x-default": continue
            assert scans[target].alts[scan.lang]==url, (url,l,target)
    print("Validated 110 URLs: 70 V2 pages + 10 hubs + 30 guides; reciprocal hreflang, canonical, game assets, learning links, and deterministic output.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--check",action="store_true");args=p.parse_args()
    if not args.check:
        for f,s in expected().items():
            dest=ROOT/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s,encoding="utf-8")
    check()
