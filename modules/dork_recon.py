import urllib.parse
from utils.banner import ok, info, head
from utils.reporter import save_report

def _encode(q: str) -> str:
    return "https://www.google.com/search?q=" + urllib.parse.quote_plus(q)

def generate_domain_dorks(domain: str) -> list[dict]:
    dorks = [
        ("Admin Panel",       f'site:{domain} inurl:admin OR inurl:login OR inurl:dashboard'),
        ("Config Files",      f'site:{domain} ext:env OR ext:cfg OR ext:conf OR ext:ini'),
        ("Exposed Docs",      f'site:{domain} ext:pdf OR ext:docx OR ext:xlsx filetype:pdf'),
        ("SQL / DB Files",    f'site:{domain} ext:sql OR ext:db OR ext:dbf'),
        ("Log Files",         f'site:{domain} ext:log'),
        ("Git Exposed",       f'site:{domain} inurl:.git'),
        ("Directory Listing", f'site:{domain} intitle:"index of"'),
        ("Subdomains",        f'site:*.{domain} -site:www.{domain}'),
        ("Sensitive Pages",   f'site:{domain} inurl:backup OR inurl:temp OR inurl:test'),
        ("API Endpoints",     f'site:{domain} inurl:api OR inurl:v1 OR inurl:v2'),
    ]
    return [{"label": l, "dork": d, "url": _encode(d)} for l, d in dorks]

def generate_email_dorks(email: str) -> list[dict]:
    dorks = [
        ("LinkedIn Mention", f'site:linkedin.com "{email}"'),
        ("Pastebin Mention", f'site:pastebin.com "{email}"'),
        ("GitHub Mention",   f'site:github.com "{email}"'),
        ("Forums",           f'"{email}" forum OR community OR post'),
        ("Data Leaks",       f'"{email}" password OR leak OR dump'),
    ]
    return [{"label": l, "dork": d, "url": _encode(d)} for l, d in dorks]

def generate_username_dorks(username: str) -> list[dict]:
    dorks = [
        ("GitHub Profile",  f'site:github.com "{username}"'),
        ("Reddit Profile",  f'site:reddit.com/user "{username}"'),
        ("Twitter / X",     f'site:x.com "{username}"'),
        ("Instagram",       f'site:instagram.com "{username}"'),
        ("Cross-Platform",  f'"{username}" social profile'),
        ("Pastebin",        f'site:pastebin.com "{username}"'),
        ("Code Mentions",   f'"{username}" site:gist.github.com OR site:replit.com'),
    ]
    return [{"label": l, "dork": d, "url": _encode(d)} for l, d in dorks]

def run(target: str, target_type: str):
    match target_type:
        case "domain":
            head(f"Domain Dorks — {target}")
            dorks = generate_domain_dorks(target)
        case "email":
            head(f"Email Dorks — {target}")
            dorks = generate_email_dorks(target)
        case "username":
            head(f"Username Dorks — {target}")
            dorks = generate_username_dorks(target)
        case _:
            dorks = []

    for d in dorks:
        ok(d["label"])
        info(f"  Dork : {d['dork']}")
        print(f"  URL  : {d['url']}\n")

    path = save_report("dork_recon", dorks)
    ok(f"Report saved → {path}")
