"""Odds to implied probability, with the margin removed. No network, no dependencies."""

def implied(odds):
    """Decimal odds (1.25), American odds ("-400", "+300") or fractional odds ("1/4") -> raw implied probability."""
    s = str(odds).strip()
    if "/" in s:
        num, den = s.split("/")
        return float(den) / (float(num) + float(den))
    if s[0] in "+-":
        v = float(s)
        return 100 / (v + 100) if v > 0 else -v / (-v + 100)
    return 1 / float(s)

def no_margin(*odds):
    """Probabilities of all outcomes of one bout, scaled to sum to 1 (the proportional method)."""
    raw = [implied(o) for o in odds]
    return [p / sum(raw) for p in raw]

if __name__ == "__main__":
    a, b = no_margin("-400", "+300")
    print("raw: %.1f%% + %.1f%% = %.1f%%" % (100 * implied("-400"), 100 * implied("+300"), 100 * (implied("-400") + implied("+300"))))
    print("margin removed: %.1f%% / %.1f%%" % (100 * a, 100 * b))        # 76.2% / 23.8%
