"""
Job scraping service — fetches real job postings from the internet.
Uses JobSpy (open-source) to scrape LinkedIn, Indeed, Glassdoor, etc.
NO API keys. NO paid services. Pure web scraping.
"""

from jobspy import scrape_jobs
import pandas as pd
from typing import Optional


class JobScraperService:
    """Scrape live job postings from multiple job boards."""

    SUPPORTED_SITES = ["indeed", "linkedin", "glassdoor", "zip_recruiter", "google"]

    def scrape(
        self,
        search_term: str,
        location: str = "",
        results_wanted: int = 15,
        site_name: list[str] = None,
        hours_old: int = 72,
    ) -> list[dict]:
        """
        Scrape live job postings.
        
        Args:
            search_term: Job title or keywords (e.g., "Data Scientist")
            location: City/state/country (e.g., "Mumbai, India")
            results_wanted: Number of results per site
            site_name: Which sites to scrape (default: indeed, linkedin)
            hours_old: Only get jobs posted within this many hours
            
        Returns:
            List of job dictionaries with title, company, description, url, etc.
        """
        if site_name is None:
            site_name = ["indeed", "linkedin"]

        # Validate site names
        valid_sites = [s for s in site_name if s in self.SUPPORTED_SITES]
        if not valid_sites:
            valid_sites = ["indeed"]

        try:
            jobs_df = scrape_jobs(
                site_name=valid_sites,
                search_term=search_term,
                location=location,
                results_wanted=results_wanted,
                hours_old=hours_old,
                country_indeed="india" if "india" in location.lower() else "usa",
            )

            if jobs_df is None or jobs_df.empty:
                return []

            return self._dataframe_to_jobs(jobs_df)

        except Exception as e:
            print(f"⚠️  Scraping error: {e}")
            return []

    def _dataframe_to_jobs(self, df: pd.DataFrame) -> list[dict]:
        """Convert JobSpy DataFrame to list of job dicts."""
        jobs = []
        for _, row in df.iterrows():
            job = {
                "title": str(row.get("title", "")) or None,
                "company": str(row.get("company_name", "")) or None,
                "location": str(row.get("location", "")) or None,
                "description": str(row.get("description", "")) or None,
                "url": str(row.get("job_url", "")) or None,
                "source": str(row.get("site", "")) or None,
                "date_posted": str(row.get("date_posted", "")) or None,
                "salary": str(row.get("min_amount", "")) or None,
                "job_type": str(row.get("job_type", "")) or None,
            }
            # Only include jobs with at least a title and description
            if job["title"] and job["description"] and len(job["description"]) > 50:
                jobs.append(job)

        return jobs
