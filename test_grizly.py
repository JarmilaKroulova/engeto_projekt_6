"""
main.py: šestý projekt do Engeto Online Python Akademie

author: Jarmila Kroulová
email: jarmilxxx@seznam.cz
""" 


from playwright.sync_api import Page


# test s použitím fixture vlastní stránky
def test_titulek(stranka):
    assert stranka.title() == "Prémiové oříšky a zdravé potraviny pro každého | Grizly"


def test_odmitnuti_vyskakovacich_oken(page: Page):
    # přejdu na stránku 
    page.goto("https://www.grizly.cz/")
    # najdu tlačítko odmítnutí a kliknu na něj
    tlacitko_odmitnuti = page.locator("#btn-cookie-accept-min")
    if tlacitko_odmitnuti.is_visible():
        tlacitko_odmitnuti.click()
    # najdu tlačítko odmítnutí a kliknu na něj
    tlacitko_pozdeji = page.locator("#onesignal-slidedown-cancel-button")
    if tlacitko_pozdeji.is_visible():
        tlacitko_pozdeji.click()
    # zkontroluju, že cookie okno zmizelo
    cookie_okno = page.locator("div.cookie-setting fancybox-content")
    assert cookie_okno.is_hidden()
    # zkontroluju, že okno zmizelo
    nabidkove_okno = page.locator("#onesignal-slidedown-dialog")
    assert nabidkove_okno.is_visible() == False


# test s použitím fixture vlastní stránky
def test_otevreni_podmenu(stranka):
    # otevřu nabídkové menu a vyberu řádek ořechy
    menu = stranka.locator("div.nav-panel__item-box [alt='Menu']")
    menu.click()
    menu_orechy = stranka.locator("#menu").get_by_role("link", name="Ořechy")
    menu_orechy.click()
    # zkontroluju, že se otevřelo podmenu
    podmenu_mandle = stranka.get_by_role("link", name="Mandle").nth(0)
    assert podmenu_mandle.is_visible()


# test s použitím fixture vlastní stránky
def test_vyplneni_vstupu(stranka):
    # kliknu na okno vstupu, vyplním ho a potvrdím stisknutím enter
    okno_vstupu = stranka.locator("#searchId")
    okno_vstupu.click()
    okno_vstupu.fill("ořechy")
    okno_vstupu.press("Enter")
    # zkontroluju, že stránka zobrazila nabídku ořechů
    assert stranka.url == "https://www.grizly.cz/?search=o%C5%99echy"


# test s použitím fixture vlastní stránky
def test_grizly_facebook(stranka):
    tlacitko_facebook = stranka.locator('a[href="https://www.facebook.com/grizlysupplements"]')
    tlacitko_facebook.click()
    stranka.wait_for_load_state("networkidle")
    assert stranka.url == "https://www.facebook.com/grizlysupplements"


# spouštění v terminálu: pytest test_grizly.py