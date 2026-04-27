import sys
import time
import itertools
import threading
from colorama import Fore, Style, init

init(autoreset=True)

BANNER = r"""
{}
  ██████╗ ███████╗██╗███╗   ██╗████████╗    ████████╗ ██████╗  ██████╗ ██╗     
 ██╔═══██╗██╔════╝██║████╗  ██║╚══██╔══╝    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     
 ██║   ██║███████╗██║██╔██╗ ██║   ██║          ██║   ██║   ██║██║   ██║██║       
 ██║   ██║╚════██║██║██║╚██╗██║   ██║          ██║   ██║   ██║██║   ██║██║       
 ╚██████╔╝███████║██║██║ ╚████║   ██║          ██║   ╚██████╔╝╚██████╔╝███████╗  
  ╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝   ╚═╝          ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝  
{}""".format(Fore.GREEN, Style.RESET_ALL)

SUBTITLE = "{}[ OSINT Recon tool v1.0 | Passive Intelligence Gathering ]{}".format(Fore.CYAN, Style.RESET_ALL)
AUTHOR   = "{}[ Strictly Passive | No Brute Force | No Active Exploits ]{}".format(Fore.YELLOW, Style.RESET_ALL)

_spinner_active = False
_spinner_thread = None

def print_banner():
    print(BANNER)
    print(SUBTITLE.center(110))
    print(AUTHOR.center(110))
    print()

def _spin(msg):
    global _spinner_active
    frames = itertools.cycle(["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"])
    while _spinner_active:
        sys.stdout.write(f"\r{Fore.CYAN}{next(frames)} {msg}{Style.RESET_ALL}")
        sys.stdout.flush()
        time.sleep(0.08)
    sys.stdout.write("\r" + " " * (len(msg) + 4) + "\r")
    sys.stdout.flush()

def start_spinner(msg="Working..."):
    global _spinner_active, _spinner_thread
    _spinner_active = True
    _spinner_thread = threading.Thread(target=_spin, args=(msg,), daemon=True)
    _spinner_thread.start()

def stop_spinner():
    global _spinner_active, _spinner_thread
    _spinner_active = False
    if _spinner_thread:
        _spinner_thread.join()

def ok(msg):   print(f"{Fore.GREEN}[+]{Style.RESET_ALL} {msg}")
def err(msg):  print(f"{Fore.RED}[-]{Style.RESET_ALL} {msg}")
def info(msg): print(f"{Fore.CYAN}[*]{Style.RESET_ALL} {msg}")
def warn(msg): print(f"{Fore.YELLOW}[!]{Style.RESET_ALL} {msg}")
def head(msg): print(f"\n{Fore.CYAN}{'─'*60}\n  {msg}\n{'─'*60}{Style.RESET_ALL}")
