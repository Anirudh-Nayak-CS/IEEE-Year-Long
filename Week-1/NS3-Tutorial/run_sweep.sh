#!/usr/bin/env bash
# Usage:
#   ./run_sweep.sh <ns3-directory> <scratch-program-name> [output.csv]
# Example:
#   ./run_sweep.sh ~/ns-3-dev per_link_throughput sweep.csv

set -euo pipefail

NS3_DIR="${1:?NS-3 directory is required}"
PROG="${2:?scratch program name is required}"
OUT="${3:-$(pwd)/sweep.csv}"

mkdir -p "$(dirname "$OUT")"
printf 'offered_mbps,link0_mbps,link1_mbps,goodput_mbps\n' > "$OUT"

for r in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do
  echo "Running offered load ${r} Mbps"
  (
    cd "$NS3_DIR"
    ./ns3 run "scratch/${PROG} --dataRate=${r}Mbps --csv=1"
  ) | tail -n 1 >> "$OUT"
done

echo "Wrote ${OUT}"
