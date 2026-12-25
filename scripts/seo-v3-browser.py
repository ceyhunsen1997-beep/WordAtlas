"""Smoke-test the new learning routes and real game entry points in Chromium."""
import argparse
import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from playwright.sync_api import sync_playwright

LANGS=("tr","en","de","es","fr","it","pt","ru","ar","ja")
LEVELS=("a1","a2","b1","b2","c1","c2")
SLUGS=("daily-vocabulary","spaced-review","crossword-strategies")
def main(base):
    assert base.endswith("/")
    failures=[]
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page(viewport={"width":360,"height":800})
        errors=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        def go(route):
            errors.clear()
            response=page.goto(urljoin(base,route),wait_until="domcontentloaded",timeout=30000)
            assert response and response.status==200,(route,response.status if response else None)
        def game(level,lang):
            page.locator("#board input").first.wait_for(timeout=15000)
            assert page.locator("#lang").input_value()==lang,(lang,page.url)
            assert page.locator("#tiers .selected").inner_text()==level.upper(),(level,page.url)
            assert page.locator("#board input").count()>10,page.url
            assert not errors,errors
        for lang in LANGS:
            pref="" if lang=="tr" else lang+"/"
            for route in ["",*(l+"/" for l in LEVELS)]:
                go(pref+route);game(route.strip("/") or "a1",lang)
            go(pref+"learn/")
            assert page.locator("h1").count()==1
            assert page.locator(".cards h2 a").count()==3
            assert page.locator(".levels a").count()==6
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
            for slug,level in zip(SLUGS,("a1","a2","b1")):
                go(pref+"learn/"+slug+"/")
                assert page.locator("h1").count()==1
                assert page.locator("summary").is_visible()
                page.locator("summary").click()
                assert page.locator("details[open] p").is_visible()
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"),page.url
                assert not errors,errors
                page.locator(".practice").first.click()
                game(level,lang)
            print(lang, "7 game routes, hub and 3 reading/exercise routes tested")
        page.set_viewport_size({"width":1440,"height":900})
        for lang in ("tr","en","ar","ja"):
            pref="" if lang=="tr" else lang+"/"
            go(pref+"learn/")
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
        browser.close()
    print("Passed 70 original game entries, 40 new learning pages, 30 guide-to-game interactions, and 4 desktop layouts.")
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--base",default="http://127.0.0.1:8077/WordAtlas/")
    main(parser.parse_args().base)
