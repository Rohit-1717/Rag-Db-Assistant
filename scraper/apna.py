from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from datetime import datetime, timezone
from app.db.mongodb import db

jobs_collection = db["jobs"]

def scrape_apna(skill: str, location: str):
    url = f"https://apna.app/jobs?search={skill}&location={location}"
    print(f"🔍 [Apna] {skill} in {location}")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(5000)

        soup = BeautifulSoup(page.content(), "html.parser")
        job_cards = soup.select("div.JobCard")

        jobs = []

        for card in job_cards:
            title = card.select_one("h3")
            company = card.select_one("p")
            location_el = card.select_one("span")

            job = {
                "title": title.text.strip() if title else "",
                "company": company.text.strip() if company else "",
                "location": location_el.text.strip() if location_el else location,
                "summary": "",
                "skill": skill,
                "source": "Apna",
                "scraped_at": datetime.now(timezone.utc)
            }

            if job["title"]:
                jobs.append(job)

        if jobs:
            jobs_collection.insert_many(jobs)
            print(f"✅ [Apna] Stored {len(jobs)} jobs")

        browser.close()
