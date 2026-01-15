from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from datetime import datetime
from app.db.mongodb import db

jobs_collection = db["jobs"]

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"


def scrape_indeed_jobs(skill: str, location: str):
    url = f"https://in.indeed.com/jobs?q={skill}&l={location}"

    print(f"🔍 Scraping: {url}")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,   # IMPORTANT: real browser mode
            slow_mo=50
        )

        context = browser.new_context(
            user_agent=USER_AGENT,
            viewport={"width": 1280, "height": 800}
        )

        page = context.new_page()
        page.goto(url, timeout=60000)

        # Accept cookies if popup appears
        try:
            page.click("button:has-text('Accept')", timeout=3000)
        except:
            pass

        # Scroll to load content
        page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
        page.wait_for_timeout(3000)

        html = page.content()
        soup = BeautifulSoup(html, "html.parser")

        job_cards = soup.select("div.job_seen_beacon")

        jobs = []

        for card in job_cards:
            title_el = card.select_one("h2.jobTitle span")
            company_el = card.select_one("span.companyName")
            location_el = card.select_one("div.companyLocation")
            summary_el = card.select_one("div.job-snippet")

            job = {
                "title": title_el.text.strip() if title_el else "",
                "company": company_el.text.strip() if company_el else "",
                "location": location_el.text.strip() if location_el else location,
                "summary": summary_el.text.strip().replace("\n", " ") if summary_el else "",
                "skill": skill,
                "source": "Indeed",
                "scraped_at": datetime.utcnow()
            }

            if job["title"]:
                jobs.append(job)

        if jobs:
            jobs_collection.insert_many(jobs)
            print(f"✅ Stored {len(jobs)} jobs in DB")
        else:
            print("⚠️ No jobs found (site blocked or layout changed)")

        browser.close()


if __name__ == "__main__":
    scrape_indeed_jobs(skill="electrician", location="Delhi")
    scrape_indeed_jobs(skill="plumber", location="Mumbai")
    scrape_indeed_jobs(skill="welder", location="Pune")
