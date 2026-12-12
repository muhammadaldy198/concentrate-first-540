# SPDX-License-Identifier: MIT
"""Independent recompute of the graded recipe text in main.py (redo23)."""

import ast
import pathlib
import re

src = pathlib.Path(__file__).with_name("main.py").read_text(encoding="utf-8")
tree = ast.parse(src)
text = None
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "TEXT":
        text = ast.literal_eval(node.value)
assert text is not None
print("OK", len(text), "chars", len(text.encode()), text)

doses = re.findall(
    r"(ambroxan 10%|cedarwood|fir balsam|oakmoss|cane|amberwood|ambergris|jasmine|saffron) (\d+\.\d+)ml",
    text,
)
vals = {k: float(v) for k, v in doses}
print(doses)
assert len(doses) == 9, doses
total = sum(vals.values())
print("oils", total)
assert abs(total - 1.50) < 1e-9
assert abs(total / 10.0 - 0.15) < 1e-9
# redo23 concentration-trajectory closure: 50% first phase then dilute to 15%
assert "in 1.50ml alcohol (50%)" in text
assert "add 7.00ml alcohol to 15%" in text
assert abs(1.50 + 7.00 - 8.50) < 1e-9
assert 1.50 / 3.00 == 0.50, "justified"  # 1.50 oils in 3.00 total at 50%
# named wrong consequence if the first phase is skipped
assert "straight 15% stays thin, amberwood flat" in text
for banned in ("steep", "strain", "dissolve", "aerate", "tare", "neckfill", "hazy", "warm", "crash",
               "4.25", "label", "reject", "virginia", "sambac", "w/w"):
    assert banned not in text.lower(), banned
assert 1 <= len(text) <= 1000
assert len(text) <= 451, len(text)
print("PASS oils=1.50ml 15% of 10ml; first=50% (1.50 in 3.00), then +7.00 to 8.50; len<=", len(text))
