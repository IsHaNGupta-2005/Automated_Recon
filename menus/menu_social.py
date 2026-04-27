from utils.banner import head, warn
from modules import social_recon

def show():
    head("Social Recon")
    print("  [1] Username Scan (All Platforms, Concurrent)")
    print("  [0] Back\n")

async def run():
    while True:
        show()
        choice = input("  Select > ").strip()
        match choice:
            case "1":
                u = input("  Enter username: ").strip()
                if u: await social_recon.run(u)
            case "0":
                break
            case _:
                warn("Invalid option")
