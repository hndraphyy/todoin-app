import asyncio
import os
from pathlib import Path
import sys

try:
    from desktop_notifier import DesktopNotifier, Icon, Urgency
    HAS_NOTIFIER = True
except ImportError:
    HAS_NOTIFIER = False

APP_DATA_DIR = os.path.join(os.path.expanduser("~"), ".todoin-app")
NOTIF_FILE = os.path.join(APP_DATA_DIR, "notif.txt")

def get_icon_path():
    exec_dir = os.path.dirname(os.path.abspath(sys.executable))
    script_dir = os.path.dirname(os.path.abspath(__file__))
    possible_paths = [
        os.path.join(script_dir, "assets", "icon.png"),
        os.path.join(exec_dir, "data", "flutter_assets", "icon.png"),
        os.path.join(exec_dir, "assets", "icon.png"),
        os.path.join(exec_dir, "icon.png"),
        os.path.join(
            exec_dir,
            "..",
            "Frameworks",
            "App.framework",
            "Resources",
            "flutter_assets",
            "icon.png",
        ),
    ]
    return next((p for p in possible_paths if os.path.exists(p)), None)

async def main():
    if not HAS_NOTIFIER:
        return

    os.makedirs(APP_DATA_DIR, exist_ok=True)
    icon_file = get_icon_path()
    app_icon = Icon(path=Path(icon_file).resolve()) if icon_file else None

    try:
        notifier = DesktopNotifier(app_name="Todoin App", app_icon=app_icon)
    except Exception:
        notifier = DesktopNotifier(app_name="Todoin App")

    while True:
        if os.path.exists(NOTIF_FILE):
            temp_file = NOTIF_FILE + ".processing"
            try:
                os.replace(NOTIF_FILE, temp_file)
                with open(temp_file, "r", encoding="utf-8") as f:
                    content = f.read().strip()
                os.remove(temp_file)

                if "|" in content:
                    title, message = content.split("|", 1)
                    await notifier.send(
                        title=title,
                        message=message,
                        urgency=Urgency.Critical,
                        icon=app_icon,
                    )
            except FileNotFoundError:
                pass
            except Exception:
                pass

        await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())
