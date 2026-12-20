from playwright.sync_api import Page, expect


def test_strona_glowna(page: Page):
    page.goto("http://localhost/playwright-learning2/")

    expect(page).to_have_url(
        "http://localhost/playwright-learning2/"
    )

def test_naglowek(page: Page):
    page.goto("http://localhost/playwright-learning2/")

    naglowek = page.get_by_role("heading", level=1)

    expect(naglowek).to_be_visible()

def test_nawigacja(page: Page):
    page.goto("http://localhost/playwright-learning2/")

    page.get_by_role("link", name="Logowanie").click()

    assert page.url.endswith("/login.php")

def test_przycisk_glowny(page: Page):
    page.goto("http://localhost/playwright-learning2/")

    page.get_by_role("link", name="Rozpocznij").click()

    assert "login.php" in page.url

