# SPDX-License-Identifier: MIT
"""Write the redo23 Baccarat Rouge 540 home recipe to /output/entry.txt."""

import os

TEXT = "540 50%-first 10ml/15%: ambroxan 10% 0.45ml, cedarwood 0.15ml, fir balsam 0.12ml, oakmoss 0.08ml, cane 0.15ml, amberwood 0.30ml, ambergris 0.15ml, jasmine 0.03ml, saffron 0.07ml in 1.50ml alcohol (50%). Seal dark 20C 2wk, turn weekly; add 7.00ml alcohol to 15%, rest 2wk; straight 15% stays thin, amberwood flat. Chill 4C 24h, filter. Patch-test forearm 24h; 2 sprays pulses, off eyes/flame; store dark; clear=settled, amberwood first on blotter."
# ponytail: 50%-first concentration phase (1.50ml oils in 1.50ml alcohol, 2wk) then dilute +7.00ml to 15% is the redo23 mechanism; straight-to-15% thin/flat failure is named in TEXT, closure recomputed in test_main.py


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
