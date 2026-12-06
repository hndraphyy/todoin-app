from datetime import datetime
from src.utils.localization import L10n

def format_iso_to_local_date(iso_str):
    if not iso_str or iso_str.startswith("0001"):
        return L10n.get("task_item", "no_deadline"), None, None
    
    bulan_indo = {
        "Jan": "Jan", "Feb": "Feb", "Mar": "Mar", "Apr": "Apr", 
        "May": "Mei", "Jun": "Jun", "Jul": "Jul", "Aug": "Agu", 
        "Sep": "Sep", "Oct": "Okt", "Nov": "Nov", "Dec": "Des"
    }
    
    try:
        if iso_str.endswith("Z"):
            iso_str = iso_str[:-1] + "+00:00"
        
        dt = datetime.fromisoformat(iso_str).astimezone()
        day = dt.strftime("%d")
        month_en = dt.strftime("%b")
        year = dt.strftime("%Y")
        time = dt.strftime("%H:%M")
        month_id = bulan_indo.get(month_en, month_en)
        
        formatted_str = f"{day} {month_id} {year}, {time}"
        return formatted_str, dt.date(), dt.time()
    except Exception:
        return L10n.get("task_item", "no_deadline"), None, None