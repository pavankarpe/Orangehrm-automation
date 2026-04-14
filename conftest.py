import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

BASE_URL = "https://opensource-demo.orangehrmlive.com/"


@pytest.fixture(scope="session")
def browser_instance():
    with sync_playwright() as p:
        browser: Browser = p.chromium.launch(headless=False, slow_mo=300)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser_instance) -> Page:
    context: BrowserContext = browser_instance.new_context(
        viewport={"width": 1280, "height": 800}
    )
    page: Page = context.new_page()
    page.goto(BASE_URL, wait_until="domcontentloaded", timeout=90_000)
    page.wait_for_selector("input[name='username']", timeout=30_000)
    yield page
    context.close()


@pytest.fixture(scope="function")
def auth_page(page) -> Page:
    from pages.login_page import LoginPage
    login = LoginPage(page)
    login.login("Admin", "admin123")
    page.wait_for_url("**/dashboard/index", timeout=20_000)
    yield page