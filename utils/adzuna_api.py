
import requests
import streamlit as st

def search_jobs(keyword, location="Hyderabad", results_per_page=10):

    app_id = st.secrets["ADZUNA_APP_ID"]
    app_key = st.secrets["ADZUNA_APP_KEY"]

    url = "https://api.adzuna.com/v1/api/jobs/in/search/1"

    params = {
        "app_id": app_id,
        "app_key": app_key,
        "what": keyword,
        "where": location,
        "results_per_page": results_per_page,
        "content-type": "application/json"
    }

    try:
        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()

        data = response.json()
        return data.get("results", [])

    except requests.RequestException:
        raise RuntimeError("Unable to connect to Adzuna. Please try again.")
