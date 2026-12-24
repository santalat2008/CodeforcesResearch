import json
import time
import urllib.error
import urllib.parse
import urllib.request


API = "https://codeforces.com/api/"
SECONDS_BETWEEN_REQUESTS = 2.1
ATTEMPTS = 6

last_request = 0.0


def wait_turn():
    global last_request
    left = SECONDS_BETWEEN_REQUESTS - (time.monotonic() - last_request)

    if left > 0:
        time.sleep(left)

    last_request = time.monotonic()


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "cf-research-script"})

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read())
        except Exception:
            return {"status": "FAILED", "comment": f"HTTP {e.code}"}
    except Exception as e:
        return {"status": "FAILED", "comment": str(e)}


def call(method, **params):
    url = API + method + "?" + urllib.parse.urlencode(params)
    comment = ""

    for attempt in range(ATTEMPTS):
        wait_turn()
        data = fetch(url)

        if data.get("status") == "OK":
            return data["result"]

        comment = data.get("comment", "")

        if "not found" in comment:
            raise LookupError(comment)
        time.sleep(5 * (attempt + 1))

    raise RuntimeError(f"{method}: {comment}")
