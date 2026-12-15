# Week 2.5 — A Multi-Path Network with NS-3 and Docker

### Read this!

This is an optional task. This involves working with what you learned in Week 2 and making it a robust, proper network and simulating through various cases.

## Goal

Create and measure a larger network with two alternative paths. Keep the endpoint applications in Docker containers and use NS-3 to model the network between them.

```text
Docker left -- TapBridge -- R1 --+-- R2 -- R4 --+-- R6 -- TapBridge -- Docker right
                                  |             |
                                  +-- R3 -- R5 -+
```

Use two routes from R1 to R6:

- Path A: R1 → R2 → R4 → R6
- Path B: R1 → R3 → R5 → R6

The drawing is a guide; choose clear link capacities and delays and record them. The endpoints are real processes in containers. The routers and links between them are simulated by NS-3.

## Build in stages

### 1. Make the topology work in NS-3

Before connecting Docker endpoints, implement the six-router topology in a regular NS-3 scenario. Add IP addresses and routes, then confirm that packets can travel from R1 to R6 along each path.

Use two alternative paths with comparable delay and capacity for the baseline. Make at least one link configurable so you can create a bottleneck later. Use the Week 1 approach to measure received goodput and per-link throughput/utilization; add packet loss and end-to-end delay if your scenario supports them.

### 2. Connect the Docker endpoints

Start from the working Week 2 TapBridge setup. Connect the left and right endpoint containers to the edge of the larger NS-3 topology. Keep the NS-3 routers as simulated nodes; do not create a Docker container for every router.

First confirm endpoint connectivity with `ping`. Then run a UDP or TCP application traffic test through the topology. Record any changes needed to the Compose file, scenario, setup script, or addressing.

### 3. Compare path and congestion cases

Run at least these cases:

1. **Baseline:** both paths have the same configured capacity and delay.
2. **Unequal paths:** increase the delay on one path and predict which path traffic will use.
3. **Congested path:** reduce the capacity of one path or increase its offered load, then compare throughput, utilization, loss, or delay.

For each case, state how the route was selected. If the current setup uses explicit routes, say so. If you can enable or implement equal-cost multipath routing with your NS-3 version, compare the distribution across the two paths and document the configuration. Do not describe two configured paths as ECMP unless traffic is actually distributed across equal-cost paths.

## Deliverables

- NS-3 scenario for the six-router, two-path topology.
- A labeled topology diagram with link capacities and delays.
- Results for the baseline, unequal-path, and congested-path cases. Include throughput/goodput and at least one congestion metric such as utilization, loss, or delay.
- A plot or table comparing the cases, plus a short explanation of what changed and why.

Commit source, configuration, scripts, and concise results. Do not commit Docker images, containers, downloaded NS-3 source trees, build directories, or large generated artifacts.
