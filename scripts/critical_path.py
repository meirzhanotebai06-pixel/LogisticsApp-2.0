#!/usr/bin/env python3
"""Critical path (CPM) for the LogisticsApp dependency map (practical work 5).

Reads docs/dependency-map/tasks.json, runs forward/backward pass and prints
ES/EF/LS/LF/slack per task and the critical path.
  python scripts/critical_path.py            # table
  python scripts/critical_path.py --plot     # also writes docs/dependency-map/dependency-map.png (needs matplotlib)
  python scripts/critical_path.py --delay T9=25   # what-if: new duration of a task
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS = ROOT / "docs" / "dependency-map" / "tasks.json"


def cpm(tasks):
    by = {t["id"]: dict(t) for t in tasks}
    order, seen = [], set()

    def visit(i):
        if i in seen:
            return
        seen.add(i)
        for d in by[i]["deps"]:
            visit(d)
        order.append(i)

    for i in by:
        visit(i)
    for i in order:
        t = by[i]
        t["es"] = max((by[d]["ef"] for d in t["deps"]), default=0)
        t["ef"] = t["es"] + t["days"]
    end = max(t["ef"] for t in by.values())
    succ = {i: [j for j in by if i in by[j]["deps"]] for i in by}
    for i in reversed(order):
        t = by[i]
        t["lf"] = min((by[s]["ls"] for s in succ[i]), default=end)
        t["ls"] = t["lf"] - t["days"]
        t["slack"] = t["ls"] - t["es"]
    return by, order, end


def critical_chain(by, order):
    crit = [i for i in order if by[i]["slack"] == 0]
    return sorted(crit, key=lambda i: by[i]["es"])


def main():
    tasks = json.loads(TASKS.read_text(encoding="utf-8"))
    for a in sys.argv[1:]:
        if a.startswith("--delay"):
            continue
    if "--delay" in sys.argv:
        tid, val = sys.argv[sys.argv.index("--delay") + 1].split("=")
        for t in tasks:
            if t["id"] == tid:
                t["days"] = int(val)
    by, order, end = cpm(tasks)
    print(f"{'ID':4} {'days':>4} {'ES':>3} {'EF':>3} {'LS':>3} {'LF':>3} {'slack':>5}  name")
    for i in sorted(by, key=lambda k: (by[k]["es"], k)):
        t = by[i]
        mark = " *" if t["slack"] == 0 else ""
        print(f"{i:4} {t['days']:>4} {t['es']:>3} {t['ef']:>3} {t['ls']:>3} {t['lf']:>3} {t['slack']:>5}  {t['name']}{mark}")
    chain = critical_chain(by, order)
    print("\nCritical path:", " -> ".join(chain), f"= {end} working days")
    if "--plot" in sys.argv:
        plot(by, chain, ROOT / "docs" / "dependency-map" / "dependency-map.png")


def plot(by, chain, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch

    cols = {}
    for i, t in by.items():
        cols.setdefault(t["es"], []).append(i)
    # layout by earliest start "level" = longest chain depth
    level = {}
    def lv(i):
        if i not in level:
            level[i] = 0 if not by[i]["deps"] else 1 + max(lv(d) for d in by[i]["deps"])
        return level[i]
    for i in by: lv(i)
    levels = {}
    for i, l in level.items(): levels.setdefault(l, []).append(i)
    import textwrap
    pos = {}
    for l, ids in levels.items():
        ids.sort()
        for k, i in enumerate(ids):
            pos[i] = (l * 4.0, -k * 2.4 + (len(ids) - 1) * 1.2)
    fig, ax = plt.subplots(figsize=(20, 9))
    ax.axis("off")
    w, h = 3.3, 1.9
    for i, t in by.items():
        for d in t["deps"]:
            (x1, y1), (x2, y2) = pos[d], pos[i]
            crit = i in chain and d in chain
            ax.annotate("", xy=(x2 - w / 2, y2), xytext=(x1 + w / 2, y1),
                        arrowprops=dict(arrowstyle="->", lw=2.4 if crit else 1.0,
                                        color="#c0392b" if crit else "#7f8c8d", shrinkA=0, shrinkB=0))
    for i, t in by.items():
        x, y = pos[i]
        crit = i in chain
        ext = t.get("external")
        fc = "#fdecea" if crit else ("#fff4e0" if ext else "#eef3f8")
        ec = "#c0392b" if crit else ("#e67e22" if ext else "#5d7a99")
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.03", fc=fc, ec=ec, lw=2.2 if crit else 1.2, zorder=3))
        label = textwrap.fill(f"{i}: {t['name']}", 30)
        ax.text(x, y + 0.3, label, ha="center", va="center", fontsize=8, zorder=4)
        ax.text(x, y - 0.68, f"{t['days']} күн | ES {t['es']} EF {t['ef']} | резерв {t['slack']}", ha="center", va="center", fontsize=7.5, color="#333", zorder=4)
    xs = [p[0] for p in pos.values()]; ys = [p[1] for p in pos.values()]
    ax.set_xlim(min(xs) - 2.2, max(xs) + 2.2); ax.set_ylim(min(ys) - 1.5, max(ys) + 1.5)
    ax.set_title("LogisticsApp: тәуелділіктер картасы және критикалық жол (қызыл)", fontsize=12)
    fig.savefig(out, dpi=150, bbox_inches="tight"); print("saved", out)


if __name__ == "__main__":
    main()
