"""The pre-fight signals of one bout: what the forecast model reads for each corner.

    export BOXERBOOK_API_KEY=...        # free key: https://boxerbook.com/developers
    python3 bout_signals.py 193203
"""
import json, os, sys, urllib.request

bout_id = int(sys.argv[1])
req = urllib.request.Request("https://boxerbook.com/v1/bouts/%d" % bout_id,
                             headers={"Authorization": "Bearer " + os.environ["BOXERBOOK_API_KEY"], "User-Agent": "bout-signals-example"})
with urllib.request.urlopen(req, timeout=30) as r:
    bout = json.load(r)

signals = bout.get("signals") or {}
print("%s vs %s, %s" % (bout["a"]["name"], bout["b"]["name"], bout["date"]))
print("%-18s %14s %14s" % ("signal", "a", "b"))
for key in ("record", "age", "layoff_days", "last5", "ko_rate", "home", "stance", "height_cm", "reach_cm", "mu"):
    print("%-18s %14s %14s" % (key, signals.get("a", {}).get(key), signals.get("b", {}).get(key)))
for name, block in (("rating only", {"p_a": signals.get("p_rating")}), ("model", bout.get("forecast")), ("market", bout.get("market"))):
    if block and block.get("p_a") is not None:
        print("%-18s P(a wins) = %.1f%%" % (name, 100 * block["p_a"]))
print("Cite:", bout["url"])
