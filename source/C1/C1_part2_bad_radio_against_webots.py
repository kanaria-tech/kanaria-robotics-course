"""The exercise C1_2_bad_radio in Webots and in the calculation without Webots, five settings with 11 numbers for LUCK each.
The same number for LUCK gives the same losses in both. The noise of the laser is not the same.

    python3 C1/C1_part2_bad_radio_against_webots.py        writes C1/C1_part2_bad_radio_against_webots.json (55 runs in Webots, 15 minutes or more)
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "tools"), str(HERE)]
from C1_part2_bad_radio_many_runs import BEST, R1, R100, one  # noqa: E402
from run_exercise import Run  # noqa: E402

once = ("best_effort", 1)
S = {"2 start once, 20%": (0.2, BEST, once), "3 best effort 60%": (0.6, BEST, R1), "4 queue 100, 40%": (0.4, R100, R1), "5 queue 1, 40%": (0.4, R1, R1), "queue 100, 30%": (0.3, R100, R1)}
if __name__ == "__main__":
    out = {}
    for name, (loss, q, start) in S.items():
        w, c = [], []
        for luck in range(1, 12):
            with Run("C1_2_bad_radio", {"LOSS": str(loss), "SCAN": repr(q), "COMMAND": repr(q), "START": repr(start), "LUCK": str(luck)}) as run:
                run.wait("Radio: |Traceback", 240)
                m = re.search(r"Result: (.*?), ([\d.]+) s", run.output()); a = re.search(r"typical (\d+) ms, oldest (\d+) ms", run.output())
            w.append(dict(luck=luck, end=m[1], seconds=float(m[2]), oldest_ms=a and int(a[2])))
            r = one((luck, loss, q, q, 0, 0.5, 0.8, start)); c.append(dict(luck=luck, end=r["end"], seconds=round(r["seconds"], 1), oldest_ms=r["oldest_ms"] and round(r["oldest_ms"])))
        out[name] = dict(webots_arrived=sum(x["end"] == "arrived" for x in w), calculated_arrived=sum(x["end"] == "arrived" for x in c),
                         same_end=sum(x["end"] == y["end"] for x, y in zip(w, c)), webots=w, calculated=c)
        print(name, {k: v for k, v in out[name].items() if isinstance(v, int)}, flush=True)
    out["same end in all settings"] = sum(v["same_end"] for v in out.values())
    print(out["same end in all settings"], "of 55")
    json.dump(out, open(HERE / "C1_part2_bad_radio_against_webots.json", "w"), indent=1)
