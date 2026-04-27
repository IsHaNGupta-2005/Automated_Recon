from utils.banner import head, warn
from modules import forensic_recon

def show():
    head("Forensic & Intelligence")
    print("  [1] Image Metadata Extractor (EXIF + GPS)")
    print("  [2] PDF Metadata Extractor")
    print("  [3] IP Address Locator")
    print("  [0] Back\n")

async def run():
    while True:
        show()
        choice = input("  Select > ").strip()
        match choice:
            case "1":
                p = input("  Enter image path: ").strip()
                if p: forensic_recon.run_image(p)
            case "2":
                p = input("  Enter PDF path: ").strip()
                if p: forensic_recon.run_pdf(p)
            case "3":
                ip = input("  Enter IP address: ").strip()
                if ip: forensic_recon.run_ip(ip)
            case "0":
                break
            case _:
                warn("Invalid option")
