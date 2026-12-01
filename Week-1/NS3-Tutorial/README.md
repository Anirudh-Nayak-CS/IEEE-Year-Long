# NS-3 Resources

- [Official NS-3 tutorial](https://www.nsnam.org/docs/tutorial/html/)
- [NS-3 model library documentation](https://www.nsnam.org/docs/models/html/)
- [Point-to-point network device model](https://www.nsnam.org/docs/models/html/point-to-point.html)

Start with `week1_per_link_throughput_starter.cc`. Copy it to the NS-3 `scratch/` directory
as `per_link_throughput.cc`. The starter currently measures forward-link throughput and
receiver goodput; extend it as described by its TODOs before relying on additional metrics.

The companion `run_sweep.sh` and `plot_sweep.py` run offered-load experiments and plot
the four-column CSV output.

From this folder, run:

```bash
bash run_sweep.sh ~/ns-3-dev per_link_throughput sweep.csv
python3 -m pip install matplotlib
python3 plot_sweep.py sweep.csv
```
