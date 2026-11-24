#!/usr/bin/env python3
"""Rebuild the EV charging price tables from data/sites.csv.

data/sites.csv is the master list. Each weekly check updates the prices in it
(and the 'checked' date), then runs this script, which writes:
  prices/latest.csv            - this week's table, cheapest first
  prices/history/YYYY-MM-DD.csv - a dated copy
  README.md                     - the table between the markers
"""
import csv
import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ["site", "postcode", "price_p_per_kwh", "operator", "speed", "how_to_pay", "price_notes", "address", "checked"]
START, END = "<!-- TABLE:START -->", "<!-- TABLE:END -->"


def load():
    with open(ROOT / "data" / "sites.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        missing = [k for k in FIELDS if k not in r]
        if missing:
            sys.exit(f"sites.csv missing columns: {missing}")
    def key(r):
        p = r["price_p_per_kwh"].strip()
        return (p == "", float(p) if p else 0, r["site"])
    return sorted(rows, key=key)


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def md_table(rows):
    out = ["| Site | Postcode | Price (p/kWh) | Operator | Speed | How to pay | Notes |",
           "|---|---|---|---|---|---|---|"]
    for r in rows:
        p = r["price_p_per_kwh"].strip()
        price = (f"{float(p):g}p" if p else "not published")
        cells = [r["site"], r["postcode"], price, r["operator"], r["speed"], r["how_to_pay"], r["price_notes"]]
        out.append("| " + " | ".join(c.replace("|", "/") for c in cells) + " |")
    return "\n".join(out)


def update_readme(rows, date):
    readme = ROOT / "README.md"
    text = readme.read_text()
    block = f"{START}\n_Last checked: {date}. {len(rows)} sites._\n\n{md_table(rows)}\n{END}"
    a, b = text.index(START), text.index(END) + len(END)
    readme.write_text(text[:a] + block + text[b:])


def main():
    date = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    rows = load()
    write_csv(ROOT / "prices" / "latest.csv", rows)
    write_csv(ROOT / "prices" / "history" / f"{date}.csv", rows)
    update_readme(rows, date)
    print(f"{len(rows)} sites written for {date}")


if __name__ == "__main__":
    main()
