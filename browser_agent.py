from playwright.sync_api import sync_playwright

# Google / DuckDuckGo search
def search_google(query):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=150)
        page = browser.new_page()

        page.goto("https://duckduckgo.com")

        page.wait_for_timeout(2000)

        page.fill("input[name='q']", query)
        page.press("input[name='q']", "Enter")

        page.wait_for_timeout(5000)

        browser.close()


# Amazon search
def search_amazon(product):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=150)
        page = browser.new_page()

        page.goto("https://www.amazon.com")

        page.wait_for_timeout(3000)

        page.fill("input[name='field-keywords']", product)
        page.press("input[name='field-keywords']", "Enter")

        page.wait_for_timeout(5000)

        browser.close()