# Task 5 - 6-Node RoutingEnv + Full Training

## Part A: Build `routing_env.py`
1. Swap the placeholder graph in `build_topology()` with the real 6-router topology (`R1..R6`) and link capacities from our Week 2.5 files.
2. Implement `ecmp_loads(G, flows)` (split each flow's demand equally across all shortest paths) and `mlu(G, loads)` (`max(load / capacity)`).
3. Finish `RoutingEnv`:
   - **State:** flow demands + per-link utilization.
   - **Action:** `K` flow indices to reroute. For each selected flow, remove its ECMP traffic and put it on the least-utilized of its `K` candidate paths (`nx.shortest_simple_paths`).
   - **Reward:** `-MLU - lam * (rerouted_demand / total_demand)` with `lam = 0.1`.

## Part B: Train & Evaluate (`train_routing.py`)
This uses `given/routing_env.py` and `given/policy.py` so you can run it independently (don't edit `given/`).
1. Train REINFORCE with a moving-average baseline on 1000 traffic matrices (seeds `0..999`).
2. Evaluate on 100 unseen test TMs (seeds `10000..10099`): **ECMP**, **random-K**, **Top-K largest**, and **RL**. Save the results to `results.csv` (`method, tm_id, mlu, rerouted_share`).
3. Plot the training curve and a bar chart of average MLU per method.
4. Sweep `K in [2, 3, 5]` and `lam in [0.0, 0.1, 0.5]`, and plot MLU vs. % traffic rerouted.

**Done when:** `check_env` passes on `routing_env.py`, your ECMP MLU matches a hand-calculated check on a small test case, and RL gets a lower average MLU than ECMP on the 100 unseen TMs.

## Stretch (optional, pick one once Part B works)
Put your script and plot in this folder (outside `given/`) and compare against fixed `K = 3`:
- **A. Adaptive K:** let the policy also choose how many flows to move (`0..5`). Aim for <= MLU than fixed K with fewer flows moved.
- **B. Disturbance penalty:** add a penalty for the *number* of flows moved on top of rerouted volume, sweep the weight, and plot MLU vs. flows moved.
- **C. Generalization:** train on light TMs (`RoutingEnv(load_scale=0.5)`) and test on heavy TMs (`load_scale=1.5`).
- **D. PPO comparison:** train SB3 PPO on `RoutingEnv` for the same number of steps as REINFORCE and plot both reward curves.
