import dns.resolver
import whois
import subprocess
import shutil
from utils.banner import ok, err, info, warn
from utils.reporter import save_report

def whois_lookup(domain: str) -> dict:
    try:
        w = whois.whois(domain)
        result = {
            "Registrar"   : w.registrar,
            "Creation Date": str(w.creation_date),
            "Expiry Date"  : str(w.expiration_date),
            "Name Servers" : ", ".join(w.name_servers) if isinstance(w.name_servers, list) else w.name_servers,
            "Registrant"   : w.org or w.name or "N/A",
        }
        return result
    except Exception as e:
        err(f"WHOIS error: {e}")
        return {}

def dns_lookup(domain: str) -> dict:
    record_types = ["A", "MX", "TXT", "NS", "CNAME"]
    results = {}
    for rtype in record_types:
        try:
            answers = dns.resolver.resolve(domain, rtype, lifetime=5)
            results[rtype] = [str(r) for r in answers]
        except Exception:
            results[rtype] = []
    return results

def subdomains(domain:str)-> list[str]:
    try:
        if not shutil.which("subdominator"):
            warn("Tool not installed")
            return[]
        cmd=["subdominator","-d",domain]
        result= subprocess.run(cmd,capture_output=True,text=True,timeout=59)
        lines=result.stdout.splitlines()
        subs=sorted(set(line.strip() for line in lines
                        if domain in line and "." in line) )
        return subs
    except Exception as e:
        err(f"subdominator error:{e}")
        return[]


def run(domain: str):
    report_data = {}

    info(f"Running WHOIS on {domain}")
    w = whois_lookup(domain)
    report_data["WHOIS"] = w
    for k, v in w.items():
        ok(f"{k}: {v}")

    info("Running DNS enumeration")
    dns_res = dns_lookup(domain)
    report_data["DNS"] = dns_res
    for rtype, records in dns_res.items():
        if records:
            ok(f"{rtype}: {', '.join(records)}")
        else:
            warn(f"{rtype}: No records")

    info("Fetching subdomains")
    subs = subdomains(domain)
    report_data["Subdomains"] = subs
    if not subs:
        warn("failing")
    report_data["Subdomains"]=subs  

    path = save_report("domain_recon", report_data)
    ok(f"Report saved → {path}")
