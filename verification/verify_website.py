from playwright.sync_api import sync_playwright

def verify_website():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # 1. Navigate to the homepage
        page.goto("http://localhost:8080")

        # 2. Verify title
        title = page.title()
        print(f"Page title: {title}")
        assert "Mumbai Bakery" in title

        # 3. Take full page screenshot
        page.screenshot(path="verification/full_page.png", full_page=True)
        print("Full page screenshot taken.")

        # 4. Verify WhatsApp button visibility
        whatsapp_btn = page.query_selector(".whatsapp-btn")
        if whatsapp_btn:
            print("WhatsApp button found.")
        else:
            print("WhatsApp button NOT found.")

        browser.close()

if __name__ == "__main__":
    verify_website()
