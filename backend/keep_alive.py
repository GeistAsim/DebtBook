import os
import threading
import time
import urllib.request
from dotenv import load_dotenv


def start_keep_alive(interval_minutes=10):
    """Pings the Render app URL at a set interval to prevent idle spin-down."""
    # Render automatically provides RENDER_EXTERNAL_URL in your environment variables
    app_url = os.getenv("SERVER_URL")

    if not app_url:
        print("RENDER_EXTERNAL_URL not found. Keep-alive will not start.")
        return

    def ping_loop():
        while True:
            time.sleep(interval_minutes * 60)
            try:
                with urllib.request.urlopen(app_url, timeout=10) as response:
                    print(f"Keep-alive ping Status: {response.status}")
            except Exception as e:
                print(f"Keep-alive ping failed: {e}")

    thread = threading.Thread(target=ping_loop, daemon=True)
    thread.start()
