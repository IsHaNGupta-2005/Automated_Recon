from utils.banner import head, info, warn
from modules import domain_recon

def show():
    head("Domain Recon")
    print("  [1] Full Domain Scan (WHOIS + DNS + Subdomains)")
    print("  [2] WHOIS Only")
    print("  [3] DNS Enumeration Only")
    print("  [4] Subdomain Discovery")
    print("  [0] Back\n")

async def run():
    while True:
        show()
        choice = input("  Select > ").strip()
        match choice:
            case "1":
                d = input("  Enter domain: ").strip()
                if d: domain_recon.run(d)
            case "2":
                d = input("  Enter domain: ").strip()
                if d:
                    r = domain_recon.whois_lookup(d)
                    for k, v in r.items(): print(f"  {k}: {v}")
            case "3":
                d = input("  Enter domain: ").strip()
                if d:
                    r = domain_recon.dns_lookup(d)
                    for t, v in r.items(): print(f"  {t}: {v}")
            case "4":
                d = input("  Enter domain: ").strip()
                if d:
                    subs = domain_recon.subdomains(d)
                    for s in subs: print(f"  {s}")
            case "0":
                break
            case _:
                warn("Invalid option")
