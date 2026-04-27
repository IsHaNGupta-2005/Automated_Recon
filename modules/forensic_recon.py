import requests
from utils.banner import ok, err, info, warn
from utils.reporter import save_report

def _gps_to_decimal(coord, ref) -> float:
    d, m, s = coord
    val = float(d) + float(m) / 60 + float(s) / 3600
    if ref in ("S", "W"):
        val = -val
    return round(val, 6)

def extract_image_metadata(path: str) -> dict:
    try:
        from PIL import Image
        from PIL.ExifTags import TAGS, GPSTAGS
    except ImportError:
        err("Pillow not installed")
        return {}

    result = {}
    try:
        img = Image.open(path)
        exif_raw = img._getexif()
        if not exif_raw:
            warn("No EXIF data found in image")
            return result

        exif = {TAGS.get(k, k): v for k, v in exif_raw.items()}
        for tag in ["Make", "Model", "DateTime", "Software", "GPSInfo"]:
            if tag in exif:
                result[tag] = str(exif[tag])

        if "GPSInfo" in exif_raw:
            gps_raw = {GPSTAGS.get(k, k): v for k, v in exif_raw.items() if TAGS.get(k) == "GPSInfo"}
            gps_data = {}
            for k, v in exif_raw.items():
                if TAGS.get(k) == "GPSInfo":
                    gps_data = {GPSTAGS.get(ik, ik): iv for ik, iv in v.items()}

            if "GPSLatitude" in gps_data and "GPSLongitude" in gps_data:
                lat = _gps_to_decimal(gps_data["GPSLatitude"], gps_data.get("GPSLatitudeRef", "N"))
                lon = _gps_to_decimal(gps_data["GPSLongitude"], gps_data.get("GPSLongitudeRef", "E"))
                maps_url = f"https://www.google.com/maps?q={lat},{lon}"
                result["GPS_Latitude"]  = lat
                result["GPS_Longitude"] = lon
                result["Google_Maps"]   = maps_url
                ok(f"GPS found → {maps_url}")
    except Exception as e:
        err(f"Image metadata error: {e}")
    return result

def extract_pdf_metadata(path: str) -> dict:
    try:
        from pypdf import PdfReader
    except ImportError:
        err("pypdf not installed")
        return {}

    result = {}
    try:
        reader = PdfReader(path)
        meta = reader.metadata
        if meta:
            for field in ["/Author", "/Creator", "/Producer", "/CreationDate", "/ModDate", "/Title", "/Subject"]:
                val = meta.get(field)
                if val:
                    result[field.lstrip("/")] = str(val)
            result["Pages"] = len(reader.pages)
    except Exception as e:
        err(f"PDF metadata error: {e}")
    return result

def ip_locate(ip: str) -> dict:
    try:
        resp = requests.get(f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,isp,org,as,proxy,mobile,hosting", timeout=10)
        data = resp.json()
        if data.get("status") != "success":
            err(f"IP lookup failed: {data.get('message', 'unknown')}")
            return {}
        return {
            "IP"      : ip,
            "Country" : data.get("country"),
            "Region"  : data.get("regionName"),
            "City"    : data.get("city"),
            "ISP"     : data.get("isp"),
            "Org"     : data.get("org"),
            "ASN"     : data.get("as"),
            "Proxy"   : data.get("proxy"),
            "VPN/Host": data.get("hosting"),
            "Mobile"  : data.get("mobile"),
        }
    except Exception as e:
        err(f"IP locate error: {e}")
        return {}

def run_image(path: str):
    info(f"Extracting EXIF from: {path}")
    data = extract_image_metadata(path)
    for k, v in data.items():
        ok(f"{k}: {v}")
    path_r = save_report("forensic_image", data)
    ok(f"Report saved → {path_r}")

def run_pdf(path: str):
    info(f"Extracting metadata from PDF: {path}")
    data = extract_pdf_metadata(path)
    for k, v in data.items():
        ok(f"{k}: {v}")
    path_r = save_report("forensic_pdf", data)
    ok(f"Report saved → {path_r}")

def run_ip(ip: str):
    info(f"Locating IP: {ip}")
    data = ip_locate(ip)
    for k, v in data.items():
        label = ok if v and v not in [False, None, ""] else warn
        if k in ("Proxy", "VPN/Host", "Mobile"):
            (ok if v else info)(f"{k}: {v}")
        else:
            ok(f"{k}: {v}")
    path = save_report("forensic_ip", data)
    ok(f"Report saved → {path}")

