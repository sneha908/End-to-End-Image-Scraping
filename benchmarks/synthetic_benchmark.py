import csv
from pathlib import Path
from urllib.parse import urlsplit
p=Path(__file__).resolve().parent
# Synthetic offline fixture; no network requests or image downloads.
rows=[(i,f"https://example.invalid/images/{i%800}.jpg" if i<950 else "invalid") for i in range(1000)]
with (p/"synthetic_urls.csv").open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["id","url"]); w.writerows(rows)
valid=set(); invalid=duplicate=0
for _,url in rows:
    parts=urlsplit(url)
    if parts.scheme not in ("http","https") or not parts.hostname: invalid+=1
    elif url in valid: duplicate+=1
    else: valid.add(url)
assert len(rows)==len(valid)+invalid+duplicate
print(dict(input=len(rows), unique_valid_syntax=len(valid), invalid=invalid, duplicates=duplicate))
