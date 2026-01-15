from scraper.indeed import scrape_indeed
from scraper.apna import scrape_apna

SKILLS = ["electrician", "plumber", "welder", "helper"]
LOCATIONS = ["Delhi", "Mumbai", "Pune", "Bangalore"]

def run_all_scrapers():
    for skill in SKILLS:
        for location in LOCATIONS:
            try:
                scrape_indeed(skill, location)
            except Exception as e:
                print(f"❌ Indeed error: {e}")

            try:
                scrape_apna(skill, location)
            except Exception as e:
                print(f"❌ Apna error: {e}")

if __name__ == "__main__":
    run_all_scrapers()
