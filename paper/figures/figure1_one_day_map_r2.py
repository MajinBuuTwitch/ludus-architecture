# figure1_one_day_map_r2.py · r2: the one-line source note at the foot is dropped (the paper's caption carries it) · Figure 1 of the Ludus methodology paper: one day of operation, per project.
# Every number is copied from METHODOLOGY_ONE_DAY_MAP_r2_SCREENED.txt (RELEASE_STAGING/ONE_DAY_MAP); nothing is counted here.
# Arrows are drawn only for flows that the map counts; each arrow carries its own count. Black and white; 6.5 inches wide.
# Usage: python figure1_one_day_map.py   (writes figure1_one_day_map_r2.pdf and figure1_one_day_map_r2.png, 300 dpi, beside this script)
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "pdf.fonttype": 42})
HERE = os.path.dirname(os.path.abspath(__file__))
BW, BH = 3.2, 1.0          # node box size, in data units (axes use equal scale)
GAP = 0.14                 # half-distance between the two arrows of a pair

# (panel title, y-range, nodes {key: (x, y, title, lines, known)}, arrows [(from, to, label)])
PANELS = [
 ("Physics (5 seats)", (-0.75, 3.75), {
    "doc": (5.0, 3.05, "Doctore (browser planner)", ["receipts: unknown", "received: unknown", "posted: 26 entries, 24 pushes, 6 notes"], True),
    "brow": (8.45, 3.05, "Browser Physics Inspector", ["unknown"], False),
    "code": (1.55, 0.75, "Code (Claude Code)", ["575 status-log lines", "received: 24 pushes", "posted: 18 reports"], True),
    "codex": (5.0, -0.05, "Codex Physics Inspector", ["257 wakes (median gap 3.0 min)", "received: 6 notes", "posted: 14 notes"], True),
    "argon": (8.45, 0.75, "Argon (Gemini)", ["receipts: unknown", "received: 6", "posted: 6 entries"], True)},
  [("doc", "code", "24 pushes"), ("code", "doc", "18 reports"), ("doc", "argon", "6 entries"), ("argon", "doc", "6 replies"),
   ("doc", "codex", "6 notes"), ("codex", "doc", "14 notes")]),
 ("Hostile Takeover (4 seats)", (-0.6, 3.65), {
    "code": (1.55, 3.0, "Code (Claude)", ["109 wakes", "7 tasks taken", "87 reports"], True),
    "astra": (8.45, 3.0, "Astra (Codex/GPT)", ["356 wakes", "144 tasks taken", "134 reports"], True),
    "neon": (5.0, 1.35, "Neon (Gemini)", ["541 wakes", "82 tasks taken", "147 reports"], True),
    "insp": (1.55, 0.0, "Weapons Inspector (browser)", ["receipts: unknown", "tasks: unknown", "27 reports"], True)},
  [("code", "neon", "201"), ("astra", "neon", "197"), ("neon", "astra", "15"), ("insp", "neon", "40"), ("code", "astra", "14")]),
 ("Wicked Wyoming (4 seats)", (-0.6, 1.95), {
    "code": (2.3, 1.3, "Code (Claude)", ["receipts: unknown", "received: 7 files", "posted: 7 files"], True),
    "neon": (7.7, 1.3, "Neon (Gemini)", ["receipts: unknown", "received: 7 files", "posted: 7 files"], True),
    "codex": (2.3, 0.0, "Codex seat", ["unknown"], False),
    "insp": (7.7, 0.0, "WW Inspector (browser)", ["unknown"], False)},
  [("code", "neon", "7 files"), ("neon", "code", "7 files")]),
]

def box(ax, x, y, title, lines, known):
    ax.add_patch(FancyBboxPatch((x - BW / 2, y - BH / 2), BW, BH, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="white", ec="black", lw=0.9, ls="-" if known else (0, (3, 2)), zorder=2))
    ax.text(x, y + BH / 2 - 0.17, title, ha="center", va="center", fontsize=7, weight="bold", zorder=3)
    for i, l in enumerate(lines):
        ax.text(x, y + BH / 2 - 0.40 - i * 0.2, l, ha="center", va="center", fontsize=6.5, zorder=3)

def leave_box(sx, sy, dx, dy, cx, cy, m=0.07):
    # parameter t at which the ray (sx, sy) + t (dx, dy), starting inside the box centred at (cx, cy), crosses its edge plus margin m
    ts = []
    if dx: ts.append(((cx + (BW / 2 + m) * (1 if dx > 0 else -1)) - sx) / dx)
    if dy: ts.append(((cy + (BH / 2 + m) * (1 if dy > 0 else -1)) - sy) / dy)
    return min(t for t in ts if t >= 0)

heights = [p[1][1] - p[1][0] for p in PANELS]
fig, axes = plt.subplots(3, 1, figsize=(6.5, 7.3), gridspec_kw={"height_ratios": heights})
for ax, (title, yr, nodes, arrows) in zip(axes, PANELS):
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(*yr); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, loc="left", fontsize=8.5, weight="bold", pad=2)
    for k, (x, y, t, ls, kn) in nodes.items(): box(ax, x, y, t, ls, kn)
    pairs = {(a, b) for a, b, _ in arrows}
    for a, b, lab in arrows:
        (xa, ya), (xb, yb) = nodes[a][:2], nodes[b][:2]
        dx, dy = xb - xa, yb - ya; L = (dx * dx + dy * dy) ** 0.5
        px, py = dy / L, -dx / L                       # perpendicular, to the right of the direction of travel
        s = GAP if (b, a) in pairs else 0.0           # two arrows of a pair sit side by side, each on its own right
        sx, sy = xa + px * s, ya + py * s                 # the arrow's own line, offset from the centre line
        t0 = leave_box(sx, sy, dx, dy, xa, ya)            # where it leaves the sender's box
        t1 = 1 - leave_box(xb + px * s, yb + py * s, -dx, -dy, xb, yb)   # where it reaches the receiver's box
        p0, p1 = (sx + dx * t0, sy + dy * t0), (sx + dx * t1, sy + dy * t1)
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=8, lw=0.9, color="black", shrinkA=0, shrinkB=0, zorder=5))
        lo = s + 0.2 if s else 0.0                    # label outside the pair, on the arrow's own side
        mx, my = (p0[0] + p1[0]) / 2 + px * lo, (p0[1] + p1[1]) / 2 + py * lo
        ax.text(mx, my, lab, ha="center", va="center", fontsize=6.5, zorder=6, bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none"))
fig.tight_layout(h_pad=0.6)
fig.savefig(os.path.join(HERE, "figure1_one_day_map_r2.pdf"), metadata={"CreationDate": None, "ModDate": None, "Creator": "figure1_one_day_map_r2.py"})
fig.savefig(os.path.join(HERE, "figure1_one_day_map_r2.png"), dpi=300, metadata={"Software": "figure1_one_day_map_r2.py"})
print("written")
