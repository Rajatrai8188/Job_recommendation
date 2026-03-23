import requests
import os
from dotenv import load_dotenv

load_dotenv()

SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")

if not SERPAPI_API_KEY or SERPAPI_API_KEY.strip() == "":
    raise ValueError("SERPAPI_API_KEY not found. Check your .env file")


def fetch_linkedin_jobs(search_query, location="India", rows=20):
    try:
        print("QUERY SENT:", search_query)
        params = {
            "engine": "google_jobs",
            "q": search_query,
            "location": location,
            "api_key": SERPAPI_API_KEY
        }

        response = requests.get("https://serpapi.com/search.json", params=params)
        data = response.json()

        print("DEBUG RESPONSE:", data)

        jobs = []

        for job in data.get("jobs_results", [])[:rows]:
            jobs.append({
                "title": job.get("title"),
                "company": job.get("company_name"),
                "location": job.get("location"),
                "description": job.get("description"),
                "link": job.get("related_links", [{}])[0].get("link")
            })

        return jobs if jobs else []

    except Exception as e:
        print(f"Error fetching LinkedIn jobs: {e}")
        return []


def fetch_naukri_jobs(search_query, location="India", rows=10):
    try:
        print("QUERY SENT:", search_query)

        params = {
            "engine": "google_jobs",
            "q": search_query,
            "location": location,
            "api_key": SERPAPI_API_KEY
        }

        response = requests.get("https://serpapi.com/search.json", params=params)
        data = response.json()

        print("DEBUG RESPONSE:", data)

        jobs = []

        for job in data.get("jobs_results", [])[:rows]:
            jobs.append({
                "title": job.get("title"),
                "company": job.get("company_name"),
                "location": job.get("location"),
                "description": job.get("description"),
                "link": job.get("related_links", [{}])[0].get("link")
            })

        return jobs if jobs else []

    except Exception as e:
        print(f"Error fetching Naukri jobs: {e}")
        return []