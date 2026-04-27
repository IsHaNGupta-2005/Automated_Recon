# OSINT Recon Toolkit

A modular, passive-only OSINT reconnaissance toolkit built with Python 3.11+ for terminal use.

## ⚠️ Legal Notice

This tool is intended strictly for **passive reconnaissance** on assets you own or have explicit authorization to investigate. It does **not** perform brute forcing, exploitation, unauthorized access, or intrusive scanning. Use responsibly and comply with applicable laws and terms of service.

---

## Features

| Module       | Description                                                                                           |
| ------------ | ----------------------------------------------------------------------------------------------------- |
| Domain Recon | WHOIS lookup, DNS records (A/MX/TXT/NS/CNAME), passive subdomain discovery                            |
| Email Recon  | Email format validation, MX record verification, breach lookup via XposedOrNot, mail blacklist checks |
| Social Recon | Concurrent username lookup across multiple platforms with profile existence checks                    |
| Phone Recon  | Telegram bot lookup automation / deep-link fallback for phone enrichment                              |
| Google Dorks | Search query generator for domain, email, and username investigations                                 |
| Web Recon    | Public webpage link extraction and footprint discovery                                                |

---

## Installation

```bash
git clone <repo>
cd osint
pip install -r requirements.txt
cp .env.example .env
python3 main.py
```

## Optional Telegram Setup (Phone Recon)

If you want automated Telegram lookup support:

1. Visit Telegram developer portal: `https://my.telegram.org/apps`
2. Create an application
3. Add credentials in `.env`

```text
TELEGRAM_API_ID=123456
TELEGRAM_API_HASH=abcdef1234567890
TELEGRAM_PHONE=+1234567890
TELEGRAM_BOT=@TrueCalleRobot
```

If credentials are not configured, the tool falls back to generating clickable Telegram bot deep links.

---

## Project Structure

```text
osint/
├── main.py
├── requirements.txt
├── .env.example
├── README.md
├── reports/
│
├── modules/
│   ├── domain_recon.py
│   ├── email_recon.py
│   ├── social_recon.py
│   ├── phone_recon.py
│   ├── dork_recon.py
│   └── web_recon.py
│
├── menus/
│   ├── menu_domain.py
│   ├── menu_email.py
│   ├── menu_social.py
│   ├── menu_phone.py
│   ├── menu_dork.py
│   └── menu_web.py
│
└── utils/
    ├── banner.py
    ├── reporter.py
    └── config.py
```

---

## Current Modules Implemented

### Domain Recon

* WHOIS lookup
* DNS record lookup
* Passive subdomain enumeration
* Timestamped reports

### Email Recon

* Regex email validation
* MX record verification
* XposedOrNot breach intelligence
* Blacklist/reputation checks

### Social Recon

* Username presence checks across platforms
* Concurrent lookups for speed
* Result summary + reports

### Phone Recon

* Telegram bot integration
* Manual deep-link fallback mode

### Google Dork Generator

* Domain dorks
* Email dorks
* Username dorks

### Web Recon

* External link extraction
* Basic footprint mapping

---

## Reports

Every successful module run automatically generates timestamped text reports:

```text
reports/domain_recon_20260426_120000.txt
reports/email_recon_20260426_120100.txt
reports/social_recon_20260426_120200.txt
```

---

## Usage

```bash
python3 main.py
```

Then choose from the interactive menu:

```text
1. Domain Recon
2. Email Recon
3. Social Recon
4. Phone Recon
5. Google Dorks
6. Web Recon
0. Exit
```

---

## Roadmap

* Metadata / EXIF analysis
* PDF intelligence extraction
* Unified master reporting
* JSON / CSV exports
* Better fallback sources for subdomain recon
* Improved social fingerprint detection

---

## Disclaimer

This project is designed for defensive research, asset inventory, and authorized reconnaissance only.
