"""Search JobDataLake directly with the owner's API key.

The key is injected by the cloud environment's network proxy for api.jobdatalake.com
(saved as a network secret on 2026-11-26), so the header below is only a placeholder.
Each call uses one credit. Usage:
    python3 tracker/jdl.py "data scientist" NL "Entry,Internship" 7d 50
"""
import json, subprocess, sys, urllib.parse

def search(query, countries, seniority="Entry,Internship", posted_within="7d", per_page=50, page=1):
    params = dict(query=query, countries=countries, seniority=seniority,
                  posted_within=posted_within, per_page=per_page, page=page)
    url = "https://api.jobdatalake.com/v1/jobs?" + urllib.parse.urlencode(params)
    out = subprocess.run(["curl", "-s", "-m", "40", "-H", "X-API-Key: proxy-injected", url],
                         capture_output=True, text=True, check=True).stdout
    data = json.loads(out)
    if "jobs" not in data:
        raise RuntimeError(f"JobDataLake error: {out[:300]}")
    return data

if __name__ == "__main__":
    a = sys.argv[1:] + [None] * 5
    d = search(a[0] or "data scientist", a[1] or "NL", a[2] or "Entry,Internship", a[3] or "7d", int(a[4] or 50))
    print(f"found {d['found']}")
    for j in d["jobs"]:
        print(" | ".join([j.get("title", ""), j.get("company_name", ""), ", ".join(j.get("locations", [])),
                          j.get("employment_type", ""), j.get("url", "")]))
