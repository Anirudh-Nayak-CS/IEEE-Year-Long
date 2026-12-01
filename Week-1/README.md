
# Week 1: Build an NS-3 Network Measurement Exercise

Create a `week1` branch, and keep the Week 1 NS-3, script, and result files in the project repository.

## Goal

Build a configurable 3-node NS-3 network and investigate congestion using measured data.

```text
n0 -- link 0 -- n1 -- link 1 -- n2
```

Send UDP traffic from `n0` to `n2` through `n1`.

## Build

Use the starter in `NS3-Tutorial/week1_per_link_throughput_starter.cc`.

Extend the starter to accept:

- link capacities
- link delays
- queue depths
- offered traffic rate
- packet size
- simulation duration
- random seed

Use 5 Mbps and 10 Mbps for the baseline links.

## Measure

For both directions of both links, collect:

- transmitted bytes
- throughput
- capacity
- utilization
- dropped packets.

At `n2`, collect received application bytes and packet loss.

Calculate:

```text
throughput (Mbps) = transmitted bytes x 8 / measurement time / 1,000,000
utilization = throughput / capacity
goodput (Mbps) = received application bytes x 8 / measurement time / 1,000,000
MLU = highest utilization among the forward links
loss = (sent packets - received packets) / sent packets
```

Keep throughput and goodput separate because link throughput includes headers.

## Run experiments

### 1. Load sweep

Run offered loads from 1 Mbps to 15 Mbps. Keep every other setting unchanged.

Record:

- offered load
- link throughput
- goodput
- loss
- utilization
- MLU.

Export the results to CSV and plot:

- offered load versus goodput
- offered load versus link throughput
- offered load versus loss
- offered load versus utilization and MLU.

Use `NS3-Tutorial/run_sweep.sh` and `NS3-Tutorial/plot_sweep.py` as starting points.

The starter provides a basic 3-node UDP run, forward-link throughput, goodput, and a
four-column CSV row. Follow its TODO comments to add:

- independent timing and link-delay settings;
- queue configuration and a random seed;
- both link directions and queue-drop tracing;
- packet-loss collection;
- utilization, MLU, and loss in the CSV row.

### 2. Capacity swap

Run the same load with:

- 5 Mbps / 10 Mbps links
- 10 Mbps / 5 Mbps links.

Ask mentees to predict which link will become the bottleneck before running it.

### 3. One additional variable

Choose one:

- packet size
- link delay
- queue depth
- TCP instead of UDP
- a second UDP flow.

State a hypothesis before the run, then compare the result.

## Resources

- [Networking basics](Networking-Basics/README.md)
- [Traffic engineering](TE-Concepts/README.md)
- [NS-3](NS3-Tutorial/README.md)
