# Task 4 - Toy Critical-Flow Env + REINFORCE

## Part A: Build the Env (`critical_flow_env.py`)
- `N = 10` flows with random demands spread across `P = 3` parallel paths (each link has capacity `1.0`, so `MLU = max path load`).
- Flows start on random paths (standing in for ECMP).
- **State:** flow demands concatenated with current path loads.
- **Action:** `K = 3` flow indices to reroute. Move each selected flow one by one to whichever path currently has the lowest load.
- **Reward:** `old_MLU - new_MLU` (`terminated=True` after 1 step).
- Also implement two simple baselines: `top_k_largest(env)` and `random_k(env)`.

## Part B: Train REINFORCE (`train_toy.py`)
This uses `given/critical_flow_env.py` so you can work on Part B independently (don't edit `given/`).
1. Use `FlowScorer` to score each flow from 3 features: `(flow demand, load of its current path, max path load)`.
2. Write `sample_k(scores, k)` to sample K **distinct** flows without replacement (Plackett-Luce: pick one, mask it out, renormalize, repeat; total log-prob is the sum of each pick's log-prob).
3. Train with REINFORCE + a moving-average baseline for 2000 episodes.
4. Evaluate on 200 unseen seeds (`>= 10_000`) comparing RL (greedy top-K scores), `top_k_largest`, and `random_k`.

**Done when:** `check_env` passes on your env, and your trained REINFORCE policy beats `top_k_largest` on the 200 unseen episodes (save the learning curve plot too).
