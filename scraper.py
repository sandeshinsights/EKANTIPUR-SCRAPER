from playwright.sync_api import sync_playwright
import json

def scrape_entertainment_news(page, limit=5):
    """Scrape top entertainment news articles"""
    # Open homepage and click Entertainment section (मनोरञ्जन)
    page.goto("https://ekantipur.com")
    page.wait_for_load_state("networkidle")
    page.click("text=मनोरञ्जन")
    page.wait_for_selector("div.category")

    # Get first N article cards
    cards = page.query_selector_all("div.category")[:limit]
    news_list = []

    for card in cards:
        try:
            title_el = card.query_selector("h2 a")
            title = title_el.text_content().strip() if title_el else None

            img_el = card.query_selector("img")
            if img_el:
                image_url = img_el.get_attribute("src") or img_el.get_attribute("data-src")
            else:
                image_url = None

            author_el = card.query_selector(".author-name a")
            author = author_el.text_content().strip() if author_el else None

            news_list.append({
                "title": title,
                "image_url": image_url,
                "category": "मनोरञ्जन",
                "author": author
            })

        except Exception as e:
            print("Error extracting article:", e)

    return news_list



def scrape_cartoon_of_the_day(page):
    page.goto("https://ekantipur.com")
    page.wait_for_load_state("networkidle")
    page.wait_for_selector(".cartoon-slider .c-slide.swiper-slide-active")

    active_slide = page.query_selector(".cartoon-slider .c-slide.swiper-slide-active")

    img_el = active_slide.query_selector("img") if active_slide else None

    if img_el:
        image_url = img_el.get_attribute("src") or img_el.get_attribute("data-src")
        title = img_el.get_attribute("alt")
    else:
        image_url = None
        title = None

    author_el = active_slide.query_selector(".author")
    author = author_el.text_content().strip() if author_el else None

    cartoon = {
        "title": title,
        "image_url": image_url,
        "author": author
    }

    return cartoon


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Task 1: Entertainment news
        entertainment_news = scrape_entertainment_news(page, limit=5)

        # Task 2: Cartoon of the Day
        cartoon_of_the_day = scrape_cartoon_of_the_day(page)

        browser.close()

    # Combine results and save JSON
    data = {
        "entertainment_news": entertainment_news,
        "cartoon_of_the_day": cartoon_of_the_day
    }

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("Saved output.json with both entertainment news and cartoon!")

if __name__ == "__main__":
    main()