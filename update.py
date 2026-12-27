#!/usr/bin/env python3
"""Switch the site to a new year's schedule: download, parse, geocode, build.

    nix-shell -p "python3.withPackages(ps: [ps.pdfplumber])" --run "python3 update.py 2027"

Stops without touching data.json if the PDF isn't published yet or doesn't check out.
"""
import json
import pathlib
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).parent
URL = ("https://files.stadtreinigung.hamburg/website/download/PDF/"
       "Auszug_INFO_Mobile_Problemstoffsammlung_{}.pdf")


def places():
    data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
    return {(l["district"], l["name"]) for l in data["locations"]}


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit("usage: update.py YEAR")
    year = sys.argv[1]
    try:
        with urllib.request.urlopen(URL.format(year), timeout=30) as r:
            pdf = r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f"No {year} schedule at {URL.format(year)} (HTTP {e.code}). Check for a new link on "
                 "https://www.stadtreinigung.hamburg/entsorgung-recycling/problemstoffe/")
    if not pdf.startswith(b"%PDF"):
        sys.exit("ERROR: the download is not a PDF")

    before = places()
    (ROOT / "schedule.pdf").write_bytes(pdf)
    for cmd in (["parse.py", year], ["geocode.py"], ["build.py", "--embed"]):
        subprocess.run([sys.executable, *cmd], cwd=ROOT, check=True)
    after = places()
    for sign, group in (("+", after - before), ("-", before - after)):
        for district, name in sorted(group):
            print(f"{sign} {district} / {name}")
    print("Check the new places on the map, then run the UAT.")


if __name__ == "__main__":
    main()
