from utils.banner import head, warn
from modules import email_recon

def show():
    head("Email Recon")
    print("  [1] Full Email Scan (Format + MX + Breach)")
    print("  [2] Format Validation Only")
    print("  [3] MX Record Check")
    print("  [4] Breach Lookup (XposedOrNot)")
    print("  [0] Back\n")

async def run():
    while True:
        show()
        choice = input("  Select > ").strip()
        match choice:
            case "1":
                e = input("  Enter email: ").strip()
                if e: email_recon.run(e)
            case "2":
                e = input("  Enter email: ").strip()
                valid = email_recon.validate_format(e)
                print(f"  Valid: {valid}")
            case "3":
                e = input("  Enter email: ").strip()
                domain = e.split("@")[-1] if "@" in e else e
                mx = email_recon.check_mx(domain)
                for r in mx: print(f"  {r}")
            case "4":
                e = input("  Enter email: ").strip()
                r = email_recon.breach_lookup(e)
                print(f"  Breached: {r['breached']}")
                for b in r.get("breaches", []): print(f"    → {b}")
            case "0":
                break
            case _:
                warn("Invalid option")
