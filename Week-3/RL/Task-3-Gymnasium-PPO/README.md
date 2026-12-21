# Task 3 - Gymnasium + SB3 PPO + Custom Env


Two files to finish:
1. `ppo_cartpole.py`:
   - Compute `random_agent_average(episodes=20)` on `CartPole-v1`.
   - Train SB3 PPO on `CartPole-v1` for 50k steps.
   - Plot episode return vs. environment steps (smoothed with a 10-episode moving average), add the random-agent average as a horizontal line, and save as `ppo_cartpole.png`.
   - Print PPO's average return over the last 10 episodes and compare sample efficiency/stability against your Task 2 REINFORCE run.
2. `toy_grid_env.py`:
   - Turn the 5x5 grid world (start `[0, 0]`, goal `[4, 4]`, actions `0=UP, 1=DOWN, 2=LEFT, 3=RIGHT`, `-1` per step, `+10` at goal, `max_steps = 50`) into a Gymnasium `Env` (`observation_space` `Box(0, size - 1, shape=(2,), dtype=np.float32)`, `action_space` `Discrete(4)`).
   - Run SB3's `check_env` on it, train PPO for 20k steps, then run 10 test episodes and print the success rate.

