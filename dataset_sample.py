"""Score the pre-fight forecasts of the public sample: accuracy and Brier score, model against rating.
No key, no dependencies. Data: https://huggingface.co/datasets/Boxerbook/boxing-fight-model-sample
"""
import csv, io, urllib.request

URL = "https://huggingface.co/datasets/Boxerbook/boxing-fight-model-sample/resolve/main/prefight_forecasts.csv"
with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "dataset-sample-example"}), timeout=60) as r:
    rows = list(csv.DictReader(io.StringIO(r.read().decode("utf-8"))))

done = [r for r in rows if r["winner"] in ("a", "b") and r["forecast_p_a"] and r["rating_p_a"]]
print("%d bouts in the file, %d with a winner" % (len(rows), len(done)))
for name, col in (("rating only", "rating_p_a"), ("model", "forecast_p_a")):
    hits = sum((float(r[col]) > 0.5) == (r["winner"] == "a") for r in done)
    brier = sum((float(r[col]) - (r["winner"] == "a")) ** 2 for r in done) / len(done)
    print("%-12s winner picked %4.1f%%   Brier %.3f" % (name, 100 * hits / len(done), brier))
