from utils.banner import head, warn
from modules import dork_recon

def show():
    head("Google Dork Generator")
    print("  [1] Domain Dorks")
    print("  [2] Email Dorks")
    print("  [3] Username Dorks")
    print("  [0] Back\n")

async def run():
    while True:
        show()
        choice = input("  Select > ").strip()
        match choice:
            case "1":
                d = input("  Enter domain: ").strip()
                if d: dork_recon.run(d, "domain")
            case "2":
                e = input("  Enter email: ").strip()
                if e: dork_recon.run(e, "email")
            case "3":
                u = input("  Enter username: ").strip()
                if u: dork_recon.run(u, "username")
            case "0":
                break
            case _:
                warn("Invalid option")
