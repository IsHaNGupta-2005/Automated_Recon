from utils.banner import head, warn
from modules import web_recon

def show():
    head("Web Recon")
    print("  [1] Scrape External Links & Emails from Homepage")
    print("  [0] Back\n")

async def run():
    while True:
        show()
        choice = input("  Select > ").strip()
        match choice:
            case "1":
                u = input("  Enter URL (e.g. https://example.com): ").strip()
                if u: web_recon.run(u)
            case "0":
                break
            case _:
                warn("Invalid option")
