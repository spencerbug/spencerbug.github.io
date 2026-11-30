"""Render published SOAM-151 estimates; never import or execute experiment code.

Requires matplotlib. Run from any directory after installing the site repository.
The input checksum fixes the published data; no new confidence interval is fitted.
"""
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/research/soam-transport"
raw = (OUT / "summary.json").read_bytes()
assert hashlib.sha256(raw).hexdigest() == "e836fa0685ffb7975235fa62f150cc3af2a561eabe46c1d1eacc6752cfe8e8a3"
data = json.loads(raw)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13,
                     "svg.fonttype": "path", "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False,
                     "axes.labelcolor": "#203343", "text.color": "#203343",
                     "xtick.color": "#203343", "ytick.color": "#203343",
                     "figure.facecolor": "white", "axes.facecolor": "white"})
names = ("E0", "Eplus", "S", "R")
labels = ("E0", "E+", "S", "R")
colors = ("#176b85", "#628bab", "#b86a26", "#795d9d")


def save(fig, name):
    fig.savefig(OUT / (name + ".svg"), metadata={"Date": None})
    svg = OUT / (name + ".svg")
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
    fig.savefig(OUT / (name + ".png"), dpi=180)
    plt.close(fig)


fig, ax = plt.subplots(figsize=(5.1, 3.5))
fig.subplots_adjust(left=.14, right=.96, bottom=.24, top=.82)
values = [data["methods"][m]["h8"] for m in names]
ax.barh(range(4), values, color=colors, height=.56)
for i, value in enumerate(values):
    ax.text(value + .009, i, f"{value:.4f}", va="center", fontsize=12)
ax.set(yticks=range(4), yticklabels=labels, xlim=(0, .355), xticks=(0, .1, .2, .3))
ax.invert_yaxis()
ax.set_xlabel("Eight-step kernel loss · lower is better", fontsize=11)
ax.axvline(data["methods"]["oracle"]["h8"], color="#334455", linestyle="--", linewidth=1.4)
ax.set_axisbelow(True); ax.grid(axis="x", alpha=.15)
fig.text(.14, .93, "Forecast accuracy", fontsize=17, weight="bold")
fig.text(.14, .86, "32 fresh rooms · dashed line: oracle", fontsize=10.5)
fig.text(.14, .045, "Measured means; S/R average two fixed seeds.", fontsize=10)
save(fig, "forecast-loss")

fig, ax = plt.subplots(figsize=(5.1, 3.5))
fig.subplots_adjust(left=.14, right=.96, bottom=.24, top=.82)
values = [data["methods"][m]["service_ms"] for m in names]
ax.barh(range(4), values, color=colors, height=.56)
for i, value in enumerate(values): ax.text(value * 1.18, i, f"{value:.2f}", va="center", fontsize=12)
ax.set(yticks=range(4), yticklabels=labels, xscale="log", xlim=(1, 900), xticks=(1, 10, 100))
ax.set_xticklabels(("1", "10", "100")); ax.minorticks_off(); ax.invert_yaxis()
ax.set_xlabel("CPU milliseconds per room · log scale", fontsize=11)
ax.set_axisbelow(True); ax.grid(axis="x", alpha=.15)
fig.text(.14, .93, "Acquisition + eight forecasts", fontsize=16, weight="bold")
fig.text(.14, .86, "32 fresh rooms · offline training excluded", fontsize=10.5)
fig.text(.14, .045, "Speed alone did not qualify any method.", fontsize=10)
save(fig, "service-cost")

fig, ax = plt.subplots(figsize=(5.1, 3.45))
fig.subplots_adjust(left=.14, right=.96, bottom=.25, top=.80)
for i, method in enumerate(("E0", "Eplus")):
    item = data["event_accuracy"][method]
    ax.errorbar(item["mean"], i, xerr=[[item["mean"] - item["lower"]], [item["upper"] - item["mean"]]],
                fmt="o", color=colors[i], capsize=5, markersize=7, linewidth=2)
    ax.text(-.034, i + .27, "Precise failure" if i == 0 else "Unresolved", fontsize=11, color=colors[i])
ax.axvline(0, color="#334455", linestyle="--", linewidth=1.4)
ax.set(yticks=(0, 1), yticklabels=("E0", "E+"), ylim=(1.6, -.5), xlim=(-.035, .022), xticks=(-.03, -.015, 0, .015))
ax.set_xlabel("Event-accuracy slack · positive is favorable", fontsize=10.5)
ax.grid(axis="x", alpha=.15)
fig.text(.14, .93, "Accuracy under ambiguity", fontsize=16, weight="bold")
fig.text(.14, .85, "16 rooms · 95% room intervals · E+ descriptive", fontsize=10)
fig.text(.14, .055, "Precision cap: .015 halfwidth. E0 meets it; E+ does not.", fontsize=9.3)
save(fig, "event-accuracy")
print("Rendered three figures as SVG and PNG from checksum-verified estimates.")
