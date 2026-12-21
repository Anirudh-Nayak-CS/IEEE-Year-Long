# Task 1 - Q-learning

Get comfortable with the basic agent/environment loop, Q-tables, and epsilon-greedy exploration before we touch neural nets.

Open `q_learning.py` and fill in the TODOs:
1. Finish `GridWorld`: 5x5 grid, start `(0,0)`, goal `(4,4)`, actions `0=UP, 1=DOWN, 2=LEFT, 3=RIGHT` (clip to grid bounds), `-1` per step, `+10` on reaching the goal, ends at goal or after `50` steps. Run `random_agent` for 100 episodes and print average reward, average episode length, and success rate.
2. Write Q-learning from scratch using NumPy on `FrozenLake-v1` (`is_slippery=False`) for 1000 episodes:
   - `Q[s, a] += alpha * (r + gamma * max(Q[s']) - Q[s, a])` (do not bootstrap from `s'` when `terminated` is True)
   - `alpha = 0.1`, `gamma = 0.99`, decay `epsilon` linearly from `1.0` to `0.01` over episodes.
3. Plot the 50-episode moving average of rewards and a heatmap of the final Q-table.
4. Test the trained Q-table for 10 episodes with `epsilon = 0` and return the success rate.

**Done when:** your test success rate on non-slippery FrozenLake is above 70%.

**If you want a challenge:** set `is_slippery=True` and see if you can hit 60%+ (the theoretical best is around 74%).
