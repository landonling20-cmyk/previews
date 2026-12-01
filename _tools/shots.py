import sys, os
sys.path.insert(0, "/home/claude/previews/_tools")
from data import BUSINESSES
from playwright.sync_api import sync_playwright
os.makedirs("/home/claude/shots", exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for x in BUSINESSES:
        url = f"file:///home/claude/previews/{x['slug']}/index.html"
        d = b.new_page(viewport={"width":1280,"height":900}); d.goto(url); d.wait_for_timeout(500)
        d.screenshot(path=f"/home/claude/shots/{x['slug']}-desktop.png", full_page=True); d.close()
        m = b.new_page(viewport={"width":390,"height":844}); m.goto(url); m.wait_for_timeout(500)
        m.screenshot(path=f"/home/claude/shots/{x['slug']}-phone.png"); m.close()
    b.close()
