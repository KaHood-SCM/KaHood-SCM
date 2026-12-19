"""Run against a loopback PHP server with the disposable KH-DB-001 seed."""
import sys
from urllib.parse import urlencode
from urllib.request import HTTPCookieProcessor, build_opener


base = f"http://127.0.0.1:{int(sys.argv[1]) if len(sys.argv) > 1 else 8000}/admin/"
stores = ["Sakenah Nasi Kukus", "Abuya Cafea"]
password = "demo-cashier-only"


def login(client, number, secret):
    data = urlencode({"submit": "1", "userName": f"cashier{number}@example.com",
                      "password": secret}).encode()
    return client.open(base + "login_act.php", data)


def denied(client):
    page = client.open(base + "dashboard.php").read().decode()
    assert "Please login" in page and "Store Dashboard:" not in page


for number, store in enumerate(stores, 1):
    client = build_opener(HTTPCookieProcessor())
    client.open(base + "login.php")
    response = login(client, number, password)
    assert response.url == base + "dashboard.php"
    for page in (response, client.open(base + "dashboard.php")):
        body = page.read().decode()
        assert "Store Dashboard:" in body and store in body and stores[2 - number] not in body
    client.open(base + "logout.php")
    denied(client)

for secret in ("wrong", password.upper(), password + " ", ""):
    client = build_opener(HTTPCookieProcessor())
    assert b"did not match" in login(client, 1, secret).read()
    denied(client)

client = build_opener(HTTPCookieProcessor())
login(client, 1, password)
login(client, 2, "wrong")
denied(client)
print("PASS: cashier store isolation, reload, logout and rejected credentials")
