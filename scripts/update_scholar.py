"""Refresh assets/scholar.json from the public Google Scholar profile.

Reads total citations, h-index, i10-index and the per-paper "Cited by"
counts, and writes them to assets/scholar.json, which site.js loads on every
page. Uses only the standard library. If Scholar blocks the request or the
page cannot be parsed, the existing file is left untouched.

Google Scholar refuses requests from GitHub's servers (HTTP 403), so when the
environment variable SERPAPI_KEY is set (a free SerpApi key, stored as a
repository secret), the numbers are read through SerpApi's Google Scholar
Author API instead. Each run uses two of the free plan's 250 monthly searches.
"""
import html
import os
import urllib.parse
import json
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = "sLoGMYAAAAAJ"
OUT = Path(__file__).resolve().parent.parent / "assets" / "scholar.json"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def key(title):
    return re.sub(r"[^a-z0-9]", "", title.lower())[:60]


def fetch(cstart):
    url = (f"https://scholar.google.com/citations?user={USER}&hl=en"
           f"&cstart={cstart}&pagesize=100&sortby=pubdate")
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def via_serpapi(api_key):
    def get(start):
        q = urllib.parse.urlencode({"engine": "google_scholar_author", "author_id": USER,
                                    "hl": "en", "num": 100, "start": start, "api_key": api_key})
        with urllib.request.urlopen(f"https://serpapi.com/search.json?{q}", timeout=60) as r:
            return json.load(r)

    data = get(0)
    stats = {}
    for row in data.get("cited_by", {}).get("table", []):
        for name, val in row.items():
            stats[name] = int(val.get("all", 0))
    papers, start = {}, 0
    while True:
        arts = data.get("articles", [])
        for a in arts:
            n = (a.get("cited_by") or {}).get("value") or 0
            if n:
                k = key(a.get("title", ""))
                papers[k] = max(int(n), papers.get(k, 0))
        if len(arts) < 100:
            break
        start += 100
        data = get(start)
    return stats.get("citations"), stats.get("h_index"), stats.get("i10_index"), papers


def via_scholar():
    first = fetch(0)
    stats = [s for s in re.findall(r'<td class="gsc_rsb_std">(\d+)</td>', first)]
    if len(stats) < 6:
        return None, None, None, {}
    citations, h, i10 = int(stats[0]), int(stats[2]), int(stats[4])

    papers = {}
    page, cstart = first, 0
    while True:
        rows = re.findall(r'class="gsc_a_at"[^>]*>(.*?)</a>.*?class="gsc_a_c">(.*?)</td>', page, re.S)
        for title, cell in rows:
            m = re.search(r">(\d+)<", cell)
            n = int(m.group(1)) if m else 0
            if n:
                k = key(html.unescape(re.sub(r"<[^>]+>", "", title)))
                papers[k] = max(n, papers.get(k, 0))
        if len(rows) < 100:
            break
        cstart += 100
        time.sleep(5)
        page = fetch(cstart)
    return citations, h, i10, papers


def main():
    api_key = os.environ.get("SERPAPI_KEY", "").strip()
    citations, h, i10, papers = via_serpapi(api_key) if api_key else via_scholar()
    if not citations or not papers:
        print("Could not read the numbers (blocked or layout changed); keeping old data.")
        return 0
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    if citations < old.get("citations", 0) * 0.8:
        print(f"Got {citations} citations, far below {old['citations']}; looks wrong, keeping old data.")
        return 0
    if not h:
        h, i10 = old.get("h"), old.get("i10")
    new = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
           "citations": citations, "h": h, "i10": i10, "papers": papers}
    if {k: v for k, v in old.items() if k != "updated"} == {k: v for k, v in new.items() if k != "updated"}:
        print("No change.")
        return 0
    OUT.write_text(json.dumps(new, indent=1) + "\n")
    print(f"Updated: {citations} citations, h-index {h}, i10-index {i10}, {len(papers)} cited papers.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # network errors, HTTP 429, captcha pages
        print(f"Scholar fetch failed ({exc}); keeping old data.")
        sys.exit(0)
