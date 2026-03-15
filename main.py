import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin

def get_xml(url):
    try:
        r = requests.get(url, timeout=20)
        r.raise_for_status()
        return BeautifulSoup(r.text, "xml")
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def get_sitemaps(sitemap_index_url):
    soup = get_xml(sitemap_index_url)
    if not soup:
        return []
    return [loc.text for loc in soup.find_all("loc")]

def get_urls_from_sitemap(sitemap_url):
    soup = get_xml(sitemap_url)
    return [loc.text for loc in soup.find_all("loc")]

def check_amp(url):
    amp_url = url.rstrip("/") + "/amp/"
    try:
        r = requests.get(amp_url, timeout=15)
        if r.status_code != 200:
            return amp_url, "AMP page not found"

        soup = BeautifulSoup(r.text, "html.parser")

        if soup.find("amp-ad"):
            return amp_url, "AMP ADS FOUND"
        else:
            return amp_url, "No AMP ads"

    except Exception as e:
        return amp_url, f"Error: {e}"

if __name__ == "__main__":
    print("Example URL: https://www.domain.com/sitemap_index.xml")
    sitemap_input = input("Enter Sitemap Index URL: ").strip()
    if not sitemap_input:
        print("Sitemap URL is required.")
        exit()

    sitemaps = get_sitemaps(sitemap_input)

    if not sitemaps:
        print("No sitemaps found or error occurred.")
        exit()

    all_urls = []
    for sm in sitemaps:
        print(f"Processing sitemap: {sm}")
        urls = get_urls_from_sitemap(sm)
        all_urls.extend(urls)

print(f"Total URLs found: {len(all_urls)}")

results = []

for url in all_urls:
    amp_url, status = check_amp(url)
    print(amp_url, status)
    results.append([amp_url, status])

with open("amp_ads_report.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["AMP URL", "Result"])
    writer.writerows(results)

print("Report saved: amp_ads_report.csv")