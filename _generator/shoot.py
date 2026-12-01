"""Скриншоты демо-сайтов как на телефоне (через установленный Edge).

Запуск: python shoot.py <base_url> slug1 slug2 ...
Сохраняет в C:\\Yan\\Projects\\leads\\screens\\:
  <slug>.png       первый экран (iPhone, 390x844, чёткость x3)
  <slug>-prices.png экран с услугами и ценами
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(r"C:\Yan\Projects\leads\screens")
OUT.mkdir(parents=True, exist_ok=True)
base, slugs = sys.argv[1].rstrip("/"), sys.argv[2:]

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge")
    phone = p.devices["iPhone 13"]
    for slug in slugs:
        ctx = browser.new_context(**{**phone, "device_scale_factor": 3})
        page = ctx.new_page()
        page.goto(f"{base}/{slug}/", wait_until="networkidle")
        page.wait_for_timeout(3000)
        page.screenshot(path=OUT / f"{slug}.png")
        # экран с услугами и ценами: ждём, пока сайт сам покажет все блоки
        page.wait_for_timeout(2500)
        page.add_style_tag(content='.demo-ribbon,.mbar{display:none!important}')
        page.evaluate("window.scrollTo(0, document.querySelector('#services button, #services .tab, #services [data-tab]').getBoundingClientRect().top + scrollY - 90)")
        page.wait_for_timeout(1500)
        page.screenshot(path=OUT / f"{slug}-prices.png")
        ctx.close()
        print("готово:", slug)
    browser.close()
