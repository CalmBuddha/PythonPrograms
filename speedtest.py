import requests
import time
import sys

# Display message when program runs
print("Please wait, testing...")

url = "https://speed.cloudflare.com"

try:
    # Download speed
    start = time.perf_counter()

    response = requests.get(f"{url}/__down?bytes=25000000", timeout=60)
    response.raise_for_status()

    duration = time.perf_counter() - start
    download = len(response.content) * 8 / duration / 1_000_000

    # Upload speed
    data = bytes(10_000_000)

    start = time.perf_counter()

    response = requests.post(f"{url}/__up", data=data, timeout=60)
    response.raise_for_status()

    duration = time.perf_counter() - start
    upload = len(data) * 8 / duration / 1_000_000

    print(f"Download: {download:.2f} Mbps")
    print(f"Upload:   {upload:.2f} Mbps")

except requests.exceptions.Timeout:
    print("Connection timed out.")
    sys.exit(1)

except requests.exceptions.ConnectionError:
    print("No internet connection or server unreachable.")
    sys.exit(1)

except requests.exceptions.RequestException as error:
    print(f"Request failed: {error}")
    sys.exit(1)
