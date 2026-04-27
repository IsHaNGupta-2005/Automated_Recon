import re
import requests
import dns.resolver
from utils.banner import ok, err, info, warn
from utils.reporter import save_report

EMAIL_RE = re.compile(r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$")

def validate_format(email: str) -> bool:
    return bool(EMAIL_RE.match(email))

def check_mx(domain: str) -> list[str]:
    try:
        answers = dns.resolver.resolve(domain, "MX", lifetime=5)
        return sorted([str(r.exchange) for r in answers])
    except Exception:
        return []

def breach_lookup(email: str) -> dict:
    try:
        url = f"https://api.xposedornot.com/v1/check-email/{email}"
        resp = requests.get(url, timeout=10)
        if resp.status_code == 404:
            return {"breached": False, "breaches": []}
        data = resp.json()
        breaches = data.get("breaches", [])
        return {"breached": bool(breaches), "breaches": breaches}
    except Exception as e:
        err(f"Breach lookup error: {e}")
        return {"breached": "unknown", "breaches": []}

def run(email: str):
    report_data = {"email": email}

    info("Validating email format")
    if validate_format(email):
        ok("Format is valid")
        report_data["format_valid"] = True
    else:
        err("Invalid email format — aborting")
        report_data["format_valid"] = False
        save_report("email_recon", report_data)
        return

    domain = email.split("@")[1]
    info(f"Checking MX records for {domain}")
    mx = check_mx(domain)
    report_data["mx_records"] = mx
    if mx:
        ok(f"MX records: {', '.join(mx)}")
    else:
        warn("No MX records — domain may not accept email")

    info("Checking breach databases via XposedOrNot")
    result = breach_lookup(email)
    report_data["breach"] = result
    if result["breached"] is True:
        err(f"BREACHED! Found in {len(result['breaches'])} breach(es):")
        for b in result["breaches"]:
            print(f"  → {b}")
    elif result["breached"] is False:
        ok("Not found in known breach databases")
    else:
        warn("Breach status unknown")

    path = save_report("email_recon", report_data)
    ok(f"Report saved → {path}")
