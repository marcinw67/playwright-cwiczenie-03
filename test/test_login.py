from playwright.sync_api import Page, expect

def test_login_page(page: Page):
    page.goto("http://localhost/playwright-learning2/login.php")

    expect(page).to_have_url(
        "http://localhost/playwright-learning2/login.php"
    )