import asyncio
import aiohttp
from utils.banner import ok, err, info, warn
from utils.reporter import save_report

PLATFORMS = {
    "GitHub"   : ("https://github.com/{}", ["Not Found", "This is not the web page you are looking for"]),
    "Reddit"   : ("https://www.reddit.com/user/{}", ["page not found", "Sorry, nobody on Reddit goes by that name"]),
    "Instagram": ("https://www.instagram.com/{}/", ["Sorry, this page isn't available"]),
    "X (Twitter)":("https://x.com/{}", ["This account doesn't exist", "Sorry, that page doesn't exist"]),
    "TikTok"   : ("https://www.tiktok.com/@{}", ["Couldn't find this account"]),
    "Pinterest": ("https://www.pinterest.com/{}/", ["Sorry! We couldn't find that page"]),
    "Medium"   : ("https://medium.com/@{}", ["Page not found"]),
    "Dev.to"   : ("https://dev.to/{}", ["404"]),
    "Keybase"  : ("https://keybase.io/{}", ["404"]),
    "Linktree" : ("https://linktr.ee/{}", ["Sorry, this page isn't available"]),
}

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; OSINTtool/1.0)"}

async def check_platform(session: aiohttp.ClientSession, platform: str, url: str, fingerprints: list[str]) -> dict:
    try:
        async with session.get(url, headers=HEADERS, timeout=aiohttp.ClientTimeout(total=10), allow_redirects=True) as resp:
            body = await resp.text(errors="ignore")
            for fp in fingerprints:
                if fp.lower() in body.lower():
                    return {"platform": platform, "url": url, "found": False}
            if resp.status == 200:
                return {"platform": platform, "url": url, "found": True}
            return {"platform": platform, "url": url, "found": False}
    except Exception:
        return {"platform": platform, "url": url, "found": None}

async def run_async(username: str) -> list[dict]:
    results = []
    async with aiohttp.ClientSession() as session:
        tasks = []
        for platform, (url_tpl, fps) in PLATFORMS.items():
            tasks.append(check_platform(session, platform, url_tpl.format(username), fps))
        results = await asyncio.gather(*tasks)
    return list(results)

async def run(username: str):
    info(f"Searching {len(PLATFORMS)} platforms for '{username}' concurrently...")
    results = await run_async(username)

    found, not_found, errors = [], [], []
    for r in results:
        if r["found"] is True:
            found.append(r)
            ok(f"FOUND on {r['platform']}: {r['url']}")
        elif r["found"] is False:
            not_found.append(r)
        else:
            errors.append(r)
            warn(f"Timeout/Error: {r['platform']}")

    warn(f"Not found on: {', '.join(r['platform'] for r in not_found)}")
    info(f"Summary: {len(found)} found, {len(not_found)} not found, {len(errors)} errors")

    path = save_report("social_recon", results)
    ok(f"Report saved → {path}")
