"""TC-027: run against a local PHP server with the unmodified KH-DB-001 seed."""
import re
import sys
from io import BytesIO
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPCookieProcessor, build_opener

from pypdf import PdfReader


base = f"http://127.0.0.1:{int(sys.argv[1]) if len(sys.argv) > 1 else 8000}/admin/"
client = build_opener(HTTPCookieProcessor())


def export(token, orders, expected=200):
    data = urlencode({"token": token, "orders[]": orders}, doseq=True).encode()
    try:
        response = client.open(base + "order_report.php", data)
    except HTTPError as error:
        assert error.code == expected and not error.read().startswith(b"%PDF"), error.code
        return
    assert response.status == expected
    assert response.headers.get_content_type() == "application/pdf"
    assert response.headers["Content-Disposition"].startswith("attachment;")
    pdf = PdfReader(BytesIO(response.read()))
    return "\n".join(page.extract_text() for page in pdf.pages)


def login(cashier):
    data = urlencode({"submit": "1", "userName": f"cashier{cashier}@example.com",
                      "password": "demo-cashier-only"}).encode()
    client.open(base + "login_act.php", data)
    tracker = client.open(base + "order_tracker.php").read().decode()
    return re.search(r'name="token" value="([a-f0-9]+)"', tracker)[1]


export("", [1], 403)
token = login(1)
export("invalid", [1], 403)
export(token, [], 422)
export(token, ["1x"], 422)
export(token, [1] * 101, 422)
report = export(token, [1, 21, 21])
assert all(text in report for text in ("Store #1", "Orders: 2", "Nasi Dagang", "7.00",
                                       "Ayam Bakar Special", "Nasi Kerabu", "Done", "18.00"))
assert report.count("Nasi Kerabu") == 1 and "Nasi Ayam" not in report and "Nasi Lemak" not in report
full = export(token, list(range(1, 25)))
assert "Order #24 total" in full and "32.00" in full
client.open(base + "logout.php")
export(token, [1], 403)
other = login(2)
export(other, [1, 21], 403)  # Store 5 has order 1 but not 21.
report = export(other, [1])
assert "Store #5" in report and "Nasi Ayam Cheese" in report and "Nasi Dagang" not in report
print("PASS: PDF contents, multi-item and multi-page orders, validation and store isolation")
