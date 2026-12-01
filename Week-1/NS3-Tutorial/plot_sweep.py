#!/usr/bin/env python3

import csv
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

input_file = sys.argv[1] if len(sys.argv) > 1 else "sweep.csv"

# TODO: Add loss, utilization, and MLU plots after adding those columns to the CSV.
with open(input_file, newline="") as file:
    rows = list(csv.DictReader(file))

offered = [float(row["offered_mbps"]) for row in rows]
link0 = [float(row["link0_mbps"]) for row in rows]
link1 = [float(row["link1_mbps"]) for row in rows]
goodput = [float(row["goodput_mbps"]) for row in rows]

plt.plot(offered, offered, "k--", label="Offered load")
plt.plot(offered, link0, "o-", label="Link n0->n1")
plt.plot(offered, link1, "s-", label="Link n1->n2")
plt.plot(offered, goodput, "^-", label="Goodput")
plt.xlabel("Offered load (Mbps)")
plt.ylabel("Rate (Mbps)")
plt.title("Traffic rates versus offered load")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("throughput_vs_load.png", dpi=150)
