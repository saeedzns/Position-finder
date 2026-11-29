"""Append new rows to tracker_data.json with de-duplication.

Usage: python3 tracker/add_rows.py tracker_data.json new_rows.json
new_rows.json is a list of row dicts with keys: country, priority, type, org, role, city, posted,
deadline, source, url, fit, eligibility (status and first_seen are filled in if missing).
A row is a duplicate if org+role+city match, or URL+role match (portal URLs can be shared by several roles).
"""
import json, sys, datetime
data_path, new_path = sys.argv[1], sys.argv[2]
d = json.load(open(data_path, encoding="utf-8")); new = json.load(open(new_path, encoding="utf-8"))
key = lambda r: (r["org"].strip().lower(), r["role"].strip().lower(), r["city"].strip().lower())
urls = {(r["url"], r["role"].strip().lower()) for r in d["rows"]}; keys = {key(r) for r in d["rows"]}
today = datetime.date.today().isoformat(); added = []
for r in new:
    if (r["url"], r["role"].strip().lower()) in urls or key(r) in keys: continue
    r.setdefault("status", "NEW"); r.setdefault("first_seen", today)
    d["rows"].append(r); urls.add((r["url"], r["role"].strip().lower())); keys.add(key(r)); added.append(r)
json.dump(d, open(data_path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"added {len(added)} of {len(new)}; total {len(d['rows'])}")
for r in added: print(" +", r["country"], "|", r["priority"], "|", r["org"], "-", r["role"])
