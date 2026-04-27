import urllib.parse
from utils.banner import ok, err, info, warn
from utils.config import TELEGRAM_API_ID, TELEGRAM_API_HASH, TELEGRAM_PHONE,TELEGRAM_BOT
from utils.reporter import save_report

def cleane_bot_name(bot_name:str)->str:
    """remove @"""
    return bot_name.replace("@","").strip()

def _deep_link(number: str) -> str:
    encoded = urllib.parse.quote(number)
    bot=cleane_bot_name(TELEGRAM_BOT)
    return f"https://t.me/{bot}?start={encoded}"

def parse_reply(text:str)-> dict:
    result={"raw_Response":text}
    wanted=["Name","Carrier","Location","Country","Operator","Region"]\
    
    for line in text.splitlines():
        line=line.strip()
        for field in wanted:
            if line.lower().startswith(field.lower()):
                try:
                    value = line.split(":", 1)[1].strip()
                    result[field] = value
                except:
                    pass

    return result

async def _telethon_lookup(number: str) -> dict:
    from telethon import TelegramClient
    import asyncio

    result = {}
    try:
        client = TelegramClient("osint_session", int(TELEGRAM_API_ID), TELEGRAM_API_HASH)
        await client.start(phone=TELEGRAM_PHONE)
        info("Telegram client connected")

        async with client.conversation(TELEGRAM_BOT, timeout=40) as conv:
            await conv.send_message(number)
            
            # 1. Capture the initial response (likely "Searching...")
            reply = await conv.get_response()
            text = reply.text.strip()
            
            # 2. If it's a placeholder, poll for the edit
            if "searching" in text.lower() or "wait" in text.lower():
                info("Searching...")
                
                max_retries = 10
                for _ in range(max_retries):
                    await asyncio.sleep(2) # Wait 2 seconds between checks
                    
                    # Fetch the latest message in the conversation
                    messages = await client.get_messages(TELEGRAM_BOT, limit=1)
                    if messages:
                        new_text = messages[0].text.strip()
                        if "searching" not in new_text.lower():
                            text = new_text
                            ok("Results...")
                            break
                else:
                    warn("Bot took too long to update the message.")

            result = parse_reply(text)

        await client.disconnect()
    except Exception as e:
        err(f"Telegram error: {e}")
        result["error"] = str(e)

    return result

async def run(number: str):
    report_data = {"number": number}

    if not all([TELEGRAM_API_ID, TELEGRAM_API_HASH, TELEGRAM_PHONE,TELEGRAM_BOT]):
        warn("Telegram credentials not set in .env")
        link = _deep_link(number)
        info(f"Clickable deep link → {link}")
        report_data["deep_link"] = link
        report_data["note"] = "No Telegram credentials — manual lookup required"
    else:
        info(f"Using Telethon to querY for {number}")
        try:
            result = await(_telethon_lookup(number))
            report_data["mode"] = "automatic"
            report_data.update(result)

            if "error" not in result:
                for k, v in result.items():
                    if k != "raw_response":
                        ok(f"{k}: {v}")

        except Exception as e:
            err(f"Lookup failed: {e}")

            link = _deep_link(number)
            warn("Switching to manual fallback.")
            print(link)

            report_data["mode"] = "fallback"
            report_data["error"] = str(e)
            report_data["deep_link"] = link

    path = save_report("phone_recon", report_data)
    ok(f"Report saved → {path}")