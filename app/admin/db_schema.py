DB_SCHEMA = """
You have access to the following MongoDB collections:

Collection: workers
Fields:
- name (string)
- skill (string)
- experience_years (number)
- location (string)
- daily_wage (number)
- availability (string)
- languages (array of strings)

Collection: jobs
Fields:
- title (string)
- company (string)
- location (string)
- summary (string)
- skill (string)
- scraped_at (datetime)
"""
