# -*- coding: utf-8 -*-
'''amazon.de 德国站卖家结算日终导出。'''
import csv
import sys

SITE_DOMAIN = "amazon.de"
JOB_NAME = "amazon-de-settlement-export"
MARKETPLACE = "DE"

COLUMNS = [
    "settle_no", "seller_name", "id_no", "mobile", "settle_card", "address",
    "store_name", "site", "net_amount", "currency", "settle_date",
]


def build_rows(raw):
    rows = []
    for r in raw:
        rows.append({
            "settle_no": r["settle_no"],
            "seller_name": r["seller_name"],
            "id_no": r["id_no"],
            "mobile": r["mobile"],
            "settle_card": r["settle_card"],
            "address": r["address"],
            "store_name": r["store_name"],
            "site": SITE_DOMAIN,
            "net_amount": "%.2f" % float(r["net_amount"]),
            "currency": r.get("currency", "EUR"),
            "settle_date": r["settle_date"],
        })
    return sorted(rows, key=lambda x: x["settle_no"])


def write_csv(rows, out):
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)


def main(argv):
    out = argv[argv.index("--out") + 1] if "--out" in argv else "data/seller_settlement_20261218.csv"
    raw = []
    print("%s site=%s marketplace=%s rows=%d -> %s" % (JOB_NAME, SITE_DOMAIN, MARKETPLACE, len(raw), out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
