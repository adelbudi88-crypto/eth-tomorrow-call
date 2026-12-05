import os

# ETH Tomorrow: Sharpest Price Call Wins $3 (make.fun).
# A single ETH forecast for Dec 6, 2026 — price call, causal thesis, and a
# precise invalidation a reader can check. One view, argued at full
# strength; no hedge, no second scenario.
#
# LIVE PRICES AT BUILD (CoinGecko, pulled 02:20 WIB 6 Dec 2026):
#   ETH $1,325.45 | BTC $43,359 | ETH/BTC 0.030569
# Primer is ALIVE: 0.0300 < 0.030569 < 0.0310 (trigger not yet hit, kill
# level not yet hit). Bounce stall $1,356 re-confirmed from hourly chart:
# post-low peak $1,355.67 at 18:00 UTC 5 Dec, no higher print since.
#
# Recalculation from live BTC (rounded $43,400, dossier formula):
#   target centre = 0.0280 x $43,400 = $1,215.20 -> band $1,195-$1,235
#   per 0.001 ratio = 0.001 x $43,400 = $43.40 -> $43
#   invalidation $ = 0.0310 x $43,400 = $1,345.40 -> about $1,345
# Re-sensus of the 37 entries posted after the 01:58 census: 0 byte-identical,
# 0 containing "0.0300"/"0.0280", max shared 4-gram < 3 — the ratio-break
# mechanism still has zero competitors in the field.
# Lessons applied: #61 (draft then revise in own words), #96 (live prices
# at build), #109/#110 (0x is uniqueness, not win rate), #111 (no dev
# score exists yet — board is hidden until R1 07:19 WIB).

ENTRY = (
    "ETH closes Dec 6 at $1,195-$1,235. The driver is the ETH/BTC ratio "
    "breaking 0.0300, not the dollar price: at BTC $43,400, every 0.001 of "
    "ratio lost is $43 of ETH, so a slide to 0.0280 maps to $1,215 even if "
    "BTC holds. The $1,243 low already broke once and the bounce stalled "
    "at $1,356, so a second test finds no fresh spot bid on a Sunday book "
    "with ETFs shut. Invalidation: a 4-hour close with ETH/BTC back above "
    "0.0310, about $1,345 at BTC $43,400."
)

# Gate: 1-600 characters.
assert 1 <= len(ENTRY) <= 600, "entry must be 1-600 characters"
# Criterion 1: a price call, a thesis and an invalidation level.
assert "ETH closes Dec 6 at $" in ENTRY, "price call must be named"
assert "0.0300" in ENTRY and "0.0280" in ENTRY, "ratio mechanism must be named"
assert "Invalidation:" in ENTRY, "invalidation must be named"
# One clear view: no hedge words anywhere.
for hedge in ("could", "maybe", "might", "likely", "perhaps", "on the other hand"):
    assert hedge not in ENTRY.lower(), f"hedge word found: {hedge}"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
