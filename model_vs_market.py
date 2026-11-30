"""Model against market for the next cards: where do the Boxerbook forecast and the market consensus differ?
One request, no key.

    python3 model_vs_market.py
"""
import json, urllib.request

URL = "https://boxerbook.com/v1/schedule?when=30d"
with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "model-vs-market-example"}), timeout=30) as r:
    schedule = json.load(r)

# forecast.p_a is the model, market.p_a the consensus with the margin removed; both are the probability of side a.
rows = [b for event in schedule["events"] for b in event["bouts"] if b.get("forecast") and b.get("market")]
rows.sort(key=lambda b: -abs(b["forecast"]["p_a"] - b["market"]["p_a"]))

print("%-10s %-42s %6s %7s %5s" % ("date", "bout", "model", "market", "gap"))
for b in rows:
    model, market = b["forecast"]["p_a"], b["market"]["p_a"]
    name = "%s vs %s" % (b["a"]["name"], b["b"]["name"])
    print("%-10s %-42s %5.0f%% %6.0f%% %+5.0f" % (b["date"], name[:42], 100 * model, 100 * market, 100 * (model - market)))
print("Source: Boxerbook, %s (as of %s)" % (schedule["attribution"]["url"], schedule["as_of"]))
