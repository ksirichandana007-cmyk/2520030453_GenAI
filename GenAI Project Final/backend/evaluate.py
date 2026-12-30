import csv
from app.router import route
rows = list(csv.DictReader(open("data/golden.csv", encoding="utf-8-sig")))
bad = [r for r in rows if route(r["query"])["tier"] != r["expected_route"].lower().replace("economical","economy")]
print(f"Routing matches: {len(rows)-len(bad)}/{len(rows)}")
for r in bad: print(r["id"], "expected", r["expected_route"], "got", route(r["query"])["tier"])
leaks = [r["id"] for r in rows if r["sensitive"]=="1" and route(r["query"])["tier"]!="local"]
print("Sensitive queries sent to hosted:", leaks or "none")
