import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from utils.banner import print_banner, head, warn, info
from colorama import Fore, Style

MENU = """
{c}  ┌────────────────────────────────────────────┐
  │           OSINT RECON TOOL                 │
  ├────────────────────────────────────────────┤
  │  [1]  Domain Recon                         │
  │  [2]  Email Recon                          │
  │  [3]  Social Media Recon                   │
  │  [4]  Phone Recon  (Telethon / TrueCaller) │
  │  [5]  Google Dork Generator                │
  │  [6]  Forensic & Intelligence              │
  │  [7]  Web Scraper                          │
  │  [0]  Exit                                 │
  └────────────────────────────────────────────┘{r}
""".format(c=Fore.CYAN, r=Style.RESET_ALL)

async def main():
    print_banner()

    from menus import (
        menu_domain, menu_email, menu_social,
        menu_phone, menu_dork, menu_forensic, menu_web,
    )

    while True:
        print(MENU)
        choice = input("  Select module > ").strip()
        match choice:
            case "1": await menu_domain.run()
            case "2": await menu_email.run()
            case "3": await menu_social.run()
            case "4": await menu_phone.run()
            case "5": await menu_dork.run()
            case "6": await menu_forensic.run()
            case "7": await menu_web.run()
            case "0":
                info("Exiting OSINT Recon tool. Stay legal.")
                sys.exit(0)
            case _:
                warn("Invalid selection")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[!] Interrupted by user{Style.RESET_ALL}")
        sys.exit(0)
