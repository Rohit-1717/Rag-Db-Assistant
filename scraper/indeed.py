from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from datetime import datetime, timezone
from app.db.mongodb import db

jobs_collection = db["jobs"]

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"


def scrape_indeed(skill: str, location: str):
    url = f"https://in.indeed.com/jobs?q={skill}&l={location}"
    print(f"🔍 [Indeed] {skill} in {location}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=50)
        context = browser.new_context(user_agent=USER_AGENT)
        page = context.new_page()
        page.goto(url, timeout=60000)

        try:
            page.click("button:has-text('Accept')", timeout=3000)
        except:
            pass

        page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
        page.wait_for_timeout(3000)

        soup = BeautifulSoup(page.content(), "html.parser")
        job_cards = soup.select("div.job_seen_beacon")

        jobs = []

        for card in job_cards:
            title = card.select_one("h2.jobTitle span")
            company = card.select_one("span.companyName")
            location_el = card.select_one("div.companyLocation")
            summary = card.select_one("div.job-snippet")

            job = {
                "title": title.text.strip() if title else "",
                "company": company.text.strip() if company else "",
                "location": location_el.text.strip() if location_el else location,
                "summary": summary.text.strip().replace("\n", " ") if summary else "",
                "skill": skill,
                "source": "Indeed",
                "scraped_at": datetime.now(timezone.utc)
            }

            if job["title"]:
                jobs.append(job)

        if jobs:
            jobs_collection.insert_many(jobs)
            print(f"✅ [Indeed] Stored {len(jobs)} jobs")

        browser.close()
