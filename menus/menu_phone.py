from utils.banner import head, warn, info
from modules import phone_recon

def show():
    head("Phone Recon")
    print("  [1] Lookup via Telethon ")
    print("  [2] Generate Deep Link (no credentials needed)")
    print("  [0] Back\n")

async def run():
    while True:
        show()
        choice = input("  Select > ").strip()
        match choice:
            case "1":
                n = input("  Enter phone (e.g. +1234567890): ").strip()
                if n: await phone_recon.run(n)
            case "2":
                n = input("  Enter phone (e.g. +1234567890): ").strip()
                if n:
                    link = phone_recon._deep_link(n)
                    info(f"Deep link → {link}")
            case "0":
                break
            case _:
                warn("Invalid option")
