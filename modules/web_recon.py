import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from utils.banner import ok, err, info, warn
from utils.reporter import save_report

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Referer": "https://www.google.com/"
}

def scrape_external_links(url: str) -> dict:
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    base_domain = urlparse(url).netloc
    result = {
        "target": url, 
        "base_domain": base_domain, 
        "external_links": [], 
        "internal_links": [], 
        "emails": [],
        "page_title": "None",
        "meta_desc": "N/A"
    }

    try:
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        for tag in soup.find_all("a", href=True):
            href = tag["href"].strip()
            full = urljoin(url, href)
            parsed = urlparse(full)

            if not parsed.scheme.startswith("http"):
                if parsed.scheme == "mailto":
                    email = parsed.path
                    if email not in result["emails"]:
                        result["emails"].append(email)
                continue

            target_netloc = parsed.netloc.lower()
            clean_base = base_domain.lower().replace("www.", "")
            clean_target = target_netloc.replace("www.", "")

            if clean_target and clean_target != clean_base:
                if full not in result["external_links"]:
                    result["external_links"].append(full)
            elif full not in result["internal_links"]:
                result["internal_links"].append(full)

        if soup.title and soup.title.string:
            result["page_title"] = soup.title.string.strip()
            
        meta = soup.find("meta", attrs={"name": "description"})
        if meta and meta.get("content"):
            result["meta_desc"] = meta["content"][:200]

    except requests.exceptions.Timeout:
        err("Request timed out")
    except requests.exceptions.HTTPError as e:
        err(f"HTTP error: {e}")
    except Exception as e:
        err(f"Scrape error: {e}")

    return result

def run(url: str):
    info(f"Scraping external links from: {url}")
    data = scrape_external_links(url)

    ok(f"Page Title : {data.get('page_title')}")
    ok(f"Meta Desc  : {data.get('meta_desc')}")

    ext = data.get("external_links", [])
    info(f"External links found: {len(ext)}")
    for link in ext[:30]:
        print(f"  → {link}")
        
    if len(ext) > 30:
        warn(f"  ... and {len(ext) - 30} more (see report)")

    emails = data.get("emails", [])
    if emails:
        info(f"Email addresses found: {len(emails)}")
        for em in emails:
            ok(f"  {em}")

    info(f"Internal links: {len(data.get('internal_links', []))}")

    path = save_report("web_recon", data)
    ok(f"Report saved → {path}")