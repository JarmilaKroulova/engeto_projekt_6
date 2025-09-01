import pytest
from playwright.sync_api import Page

@pytest.fixture
def stranka(page: Page):
    page.goto("https://www.grizly.cz/")
    tlacitko_odmitnuti = page.locator("#btn-cookie-accept-min")
    if tlacitko_odmitnuti.is_visible():
        tlacitko_odmitnuti.click()
    return page
