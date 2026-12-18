"""CR-004: python3 tests/functional/tracking.py [revision] from repo root.

Requires local passwordless mysql root (as in connect.example.php), PHP mysqli
and a free loopback port 8026. Only the generated database is populated.
"""
import hashlib
import re
import secrets
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from statistics import median
from urllib.request import urlopen


revision = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
db = "cr004_" + secrets.token_hex(6)


def sql(statement, database=db):
    return subprocess.check_output(
        ["mysql", "-uroot", "-BN", *([database] if database else [])],
        input=statement, text=True
    ).strip()


def page(path, data=None):
    with urlopen("http://127.0.0.1:8026/" + path, data, timeout=5) as response:
        return response.read()


def benchmark(n):
    # Ten stores reuse order numbers. Each order has two distinct item rows.
    for start in range(0, n, 500):
        rows = [
            f"({i % 10 + 1},{i // 10 + 1},'Dish-{i}-{j}',3,1,3,'Ordered','2026-12-01 12:00:00',0,5)"
            for i in range(start, start + 500) for j in (1, 2)
        ]
        sql("INSERT INTO kahoodtracker_order "
            "(storeID,orderID,food,price,qty,total,status,order_date,giveStar,foodETA) VALUES "
            + ",".join(rows))
    sql("ANALYZE TABLE kahoodtracker_order")
    order = n // 10
    first = 2 * n - 1
    path = f"tracking.php?storeID=10&orderID={order}"
    print(n, "orders")
    source = (root / "public/tracking.php").read_text()
    queries = re.findall(r'"(SELECT [^"]+ FROM kahoodtracker_order WHERE storeID[^"]+)"', source)
    assert queries
    for query in queries:
        query = query.replace("$storeID", "10").replace("$orderID", str(order))
        print(query, sql("EXPLAIN " + query))
    times = []
    for i in range(105):
        start = time.perf_counter()
        body = page(path)
        elapsed = (time.perf_counter() - start) * 1000
        if i >= 5:
            times.append(elapsed)
        assert f"#{order}<".encode() in body and b"Order Received" in body
        assert body.count(b"Dish-") == 2 and b"Store-10" in body
        for j in (1, 2):
            assert f"Dish-{n-1}-{j}<".encode() in body
        assert f"tracking_cancel.php?ref={first}\"".encode() in body
    # head.php adds the current Unix timestamp to the stylesheet URL.
    body = re.sub(rb"style\.css\?v=\d+", b"style.css", body)
    print("median ms", round(median(times), 3), "HTML", hashlib.sha256(body).hexdigest())
    assert b"location.href='insert.php'" in page(path + "0")
    group = f"storeID=10 AND orderID={order}"
    for target, lookup in [(first, path), (first + 1, f"tracking.php?ref={first+1}")]:
        cancel = f"tracking_cancel.php?ref={target}"
        assert f'href="{cancel}"'.encode() in page(lookup)
        page(cancel)
        assert sql("SELECT id FROM kahoodtracker_order WHERE status='Cancelled'") == str(target)
        sql(f"UPDATE kahoodtracker_order SET status='Done' WHERE {group}")
        rating = f"tracking_star.php?ref={target}"
        assert f'action="{rating}"'.encode() in page(lookup)
        page(rating, b"star=5")
        assert sql("SELECT id FROM kahoodtracker_order WHERE giveStar=5") == str(target)
        sql(f"UPDATE kahoodtracker_order SET status='Ordered', giveStar=0 WHERE {group}")
    sql("TRUNCATE TABLE kahoodtracker_order")


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    print(subprocess.check_output(["git", "rev-parse", revision + "^{commit}"], text=True).strip())
    for name in ("public/tracking.php", "public/tracking_cancel.php", "public/tracking_star.php",
                 "app/core/head.php", "app/core/navbar.php", "app/core/footer.php",
                 "database/connect.example.php", "database/schema.sql"):
        dest = root / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(subprocess.check_output(["git", "show", f"{revision}:{name}"]))
    config = (root / "database/connect.example.php").read_text()
    assert '$database = "kahoodtracker";' in config
    (root / "database/connect.php").write_text(config.replace('"kahoodtracker"', f'"{db}"'))
    sql(f"CREATE DATABASE {db}", None)
    try:
        sql((root / "database/schema.sql").read_text())
        sql("SET FOREIGN_KEY_CHECKS=0; INSERT INTO kahoodtracker_cashier VALUES " +
            ",".join(f"({i},{i},'test','demo')" for i in range(1, 11)) +
            "; SET FOREIGN_KEY_CHECKS=1; INSERT INTO kahoodtracker_store VALUES " +
            ",".join(f"({i},'Store-{i}',{i},'','','Open','','')" for i in range(1, 11)))
        with subprocess.Popen(["php", "-d", f"session.save_path={root}", "-S",
                               "127.0.0.1:8026", "-t", "public"], cwd=root,
                              stderr=subprocess.DEVNULL) as server:
            try:
                time.sleep(0.3)
                if server.poll() is not None:
                    raise RuntimeError("PHP server failed to start")
                for size in (1000, 10000):
                    benchmark(size)
            finally:
                server.terminate()
    finally:
        sql(f"DROP DATABASE {db}", None)
