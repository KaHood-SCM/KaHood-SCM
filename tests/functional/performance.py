"""TC-NFR-002: run against a local server with the KH-DB-001 seed."""
import csv
import sys
import time
from http.client import HTTPException
from urllib.request import build_opener, HTTPCookieProcessor, HTTPRedirectHandler


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


client = build_opener(HTTPCookieProcessor(), NoRedirect())
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["page", "request", "status", "ms", "correct_content", "pass"])
failed = False
for page, expected in [
    ("menu.php", ("Sakenah Nasi Kukus", "Nasi Dagang", "Ayam Bakar Special")),
    ("tracking.php?ref=36", ("Sakenah Nasi Kukus", "Nasi Dagang", "Done", "RM 7.00", "#1<")),
]:
    passed = 0
    for i in range(1, 31):
        url = f"http://127.0.0.1:{port}/{page}"
        start = time.perf_counter()
        try:
            with client.open(url, timeout=5) as response:
                body = response.read()
                status = response.status
        except (OSError, HTTPException) as error:
            status = getattr(error, "code", type(error).__name__)
            body = b""
        elapsed = time.perf_counter() - start
        correct = all(text.encode() in body for text in expected) and b"</html>" in body.lower()
        ok = status == 200 and correct and elapsed <= 3
        writer.writerow([page, i, status, round(elapsed * 1000, 3), correct, ok])
        passed += ok
    print(f"{page}: {passed}/30", file=sys.stderr)
    failed |= passed < 29
sys.exit(int(failed))
