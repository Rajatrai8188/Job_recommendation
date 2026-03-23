from apify_client import ApifyClient
import os
from dotenv import load_dotenv

load_dotenv()

APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")

if not APIFY_API_TOKEN or APIFY_API_TOKEN.strip() == "":
    raise ValueError("APIFY_API_TOKEN not found. Check your .env file")

apify_client = ApifyClient(APIFY_API_TOKEN)

LINKEDIN_ACTOR_ID = "BHzefUZlZRKWxkTck"
NAUKRI_ACTOR_ID = "wsrn5gy5C4EDeYCcD"


def fetch_linkedin_jobs(search_query, location="india", rows=20):
    try:
        run_input = {
            "title": search_query,
            "location": location,
            "rows": rows,
            "proxy": {
                "useApifyProxy": True,
                "apifyProxyGroups": ["RESIDENTIAL"],
            },
        }

        run = apify_client.actor(LINKEDIN_ACTOR_ID).call(run_input=run_input)
        jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
        return jobs if jobs else []

    except Exception as e:
        print(f"Error fetching LinkedIn jobs: {e}")
        return []


def fetch_naukri_jobs(search_query, location="india", rows=10):
    try:
        run_input = {
            "keywords": search_query,
            "location": location,
            "maxJobs": rows,
            "freshness": "all",
            "sortby": "relevance",
            "experience": "all",
        }

        run = apify_client.actor(NAUKRI_ACTOR_ID).call(run_input=run_input)
        jobs = list(apify_client.dataset(run["defaultDatasetId"]).iterate_items())
        return jobs if jobs else []

    except Exception as e:
        print(f"Error fetching Naukri jobs: {e}")
        return []