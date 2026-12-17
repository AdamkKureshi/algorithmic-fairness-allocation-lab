"""Smoke test a locally running P02 release and regenerate review screenshots."""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import sys

assets = Path(__file__).resolve().parents[1] / "assets"
assets.mkdir(exist_ok=True)
port = int(sys.argv[1]) if len(sys.argv)>1 else 8501
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(viewport={"width":1520,"height":1160}, reduced_motion="reduce")
    page.set_default_timeout(20000)
    page.goto(f"http://127.0.0.1:{port}")
    page.get_by_text("18,282.43", exact=True).first.wait_for()
    page.locator(".js-plotly-plot:visible").nth(1).wait_for()
    page.wait_for_timeout(900)
    page.screenshot(path=assets/"overview.png")
    with page.expect_download() as download:
        page.get_by_role("button", name="Download scenario ZIP").click()
    with ZipFile(download.value.path()) as z:
        assert z.testzip() is None and "budget_sweep.csv" in z.namelist()
    page.get_by_role("tab", name="Budget sensitivity").click()
    page.get_by_text("How does the budget change outcomes?",exact=True).wait_for()
    page.wait_for_timeout(700)
    page.screenshot(path=assets/"sensitivity.png")
    page.get_by_role("tab",name="Districts",exact=True).click()
    page.locator(".js-plotly-plot:visible").nth(2).wait_for()
    page.get_by_role("tab",name="Methods & data").click()
    for name in ("strategies","districts"):
        with page.expect_download() as download:
            page.get_by_role("button",name=f"Download {name} CSV").click()
        assert len(download.value.path().read_text().splitlines()) == (6 if name=="strategies" else 61)
    page.set_viewport_size({"width":390,"height":1450})
    page.get_by_role("tab",name="Compare strategies").click()
    page.reload()
    page.locator(".js-plotly-plot:visible").nth(1).wait_for()
    page.wait_for_timeout(800)
    page.screenshot(path=assets/"narrow.png")
    assert not page.locator('[data-testid="stException"]').count()
    browser.close()
    print("Four tabs, three downloads and two viewport widths checked.")
