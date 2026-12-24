import urllib.request
import urllib.error
from datetime import datetime

URL = "http://localhost:30449"

try:
    response = urllib.request.urlopen(URL, timeout=10)
    print(f"[{datetime.now()}] APPLICATION UP - HTTP {response.status}")

except urllib.error.HTTPError as e:
    print(f"[{datetime.now()}] APPLICATION RESPONDING - HTTP {e.code}")

except Exception as e:
    print(f"[{datetime.now()}] APPLICATION DOWN - {e}")
