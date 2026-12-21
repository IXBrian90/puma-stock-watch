# Prints "yes" if the wanted size can be bought, else "no".
import json, os, sys, urllib.request
SIZE = os.environ.get("SIZE_LABEL", "UK 4.5")
api = "https://my.puma.com/on/demandware.store/Sites-MY-Site/en_MY/Product-Variation?pid=309197&dwvar_309197_color=01&format=ajax"
req = urllib.request.Request(api, headers={
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest"})
data = json.load(urllib.request.urlopen(req, timeout=60))
sizes = next(a for a in data["product"]["variationAttributes"] if a["attributeId"] == "size")["values"]
match = [v for v in sizes if v["displayValue"] == SIZE]
if not match:
    print(f"{SIZE} not listed", file=sys.stderr); print("no"); sys.exit(0)
print(f"{SIZE} selectable={match[0]['selectable']}", file=sys.stderr)
print("yes" if match[0]["selectable"] else "no")
