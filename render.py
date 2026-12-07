"""Membuat banner.png dan footer.png dari banner.html dan footer.html.

Pemakaian:
    pip install playwright
    playwright install chromium
    python render.py

Hasilnya tersimpan di folder induk (assets/).
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

here = Path(__file__).resolve().parent
out = here.parent

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1200, "height": 340}, device_scale_factor=2)
    for name, selector in (("banner", ".banner"), ("footer", ".footer")):
        page.goto((here / f"{name}.html").as_uri())
        page.wait_for_timeout(400)
        page.locator(selector).screenshot(path=str(out / f"{name}.png"), omit_background=True)
    browser.close()

print(f"Selesai: banner.png dan footer.png tersimpan di {out}")
