import os
import datetime
from utils.config import REPORTS_DIR

def save_report(module_name: str, data: dict | list | str) -> str:
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{module_name}_{timestamp}.txt"
    filepath = os.path.join(REPORTS_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"OSINT Recon tool — {module_name.upper()} Report\n")
        f.write(f"Generated : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")

        if isinstance(data, str):
            f.write(data)
        elif isinstance(data, dict):
            for k, v in data.items():
                f.write(f"{k}: {v}\n")
        elif isinstance(data, list):
            for item in data:
                if isinstance(item, dict):
                    for k, v in item.items():
                        f.write(f"  {k}: {v}\n")
                    f.write("\n")
                else:
                    f.write(f"{item}\n")

    return filepath
