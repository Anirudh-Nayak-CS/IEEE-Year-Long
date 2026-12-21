# RL Tasks and Resources

Here are the coding tasks for Rl. Work through them in order.

If a task needs a pre-built environment or helper, it's already sitting in that folder's `given/` directory (Don't modify `given/` directory guys, write your code outside it).

- Just a few things to note

Don't depend completely on AI or get it to write your code for you. Struggle with the docs, experiment, break things, debug, and figure stuff out yourself. That is the whole point!

If you just AI-generate everything, I *will* know. And I'll either send Voldemort after you.

![alt text](image.png)

Don't hesitate to reach out to us if you are stuck.


## Tasks

| # | Folder | What you're doing | What is expected |
|---|---|---|---|
| 1 | `Task-1-QLearning/` | GridWorld + FrozenLake Q-learning | >70% test success on FrozenLake |
| 2 | `Task-2-REINFORCE/` | REINFORCE on CartPole (with & without baseline) | Reward curves plotted, >150 avg return |
| 3 | `Task-3-Gymnasium-PPO/` | SB3 PPO on CartPole + your own GridWorld Env | PPO vs random/REINFORCE plot, `check_env` passes |
| 4 | `Task-4-ToyCriticalFlow/` | Toy critical-flow Env + REINFORCE | `check_env` passes, RL beats Top-K largest |
| 5 | `Task-5-RoutingRL/` | 6-node RoutingEnv + full TM training (+ stretch) | ECMP check passes, RL beats ECMP MLU on unseen TMs |

## Getting Started & Resources
- Packages needed: `pip install numpy matplotlib torch gymnasium stable-baselines3 networkx pandas scipy`
- **No AI copy-paste:** Don't depend completely on AI or generate your code using AI. Struggle with the docs and write it yourself—that's the whole point. If you just AI-generate it, I *will* know, and I'll either send Voldemort after you or, worse, come for you myself.

- YT Videos : https://youtube.com/playlist?list=PLqYmG7hTraZDM-OYHWgPebj2MfCFzFObQ&si=d_AyDSyTHsC3NtzK

</br>

- Other Docs:

- PyTorch basics: https://pytorch.org/tutorials/beginner/basics/intro.html

- FrozenLake docs: https://gymnasium.farama.org/environments/toy_text/frozen_lake/

- Spinning Up (Policy Optimization): https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html

- Gymnasium docs: https://gymnasium.farama.org/

- Making a custom env: https://gymnasium.farama.org/introduction/create_custom_env/

- Stable-Baselines3 docs: https://stable-baselines3.readthedocs.io/

- CFR-RL paper: https://arxiv.org/abs/2004.11986

- SciPy `linprog` (HiGHS): https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html

- NetworkX docs: https://networkx.org/documentation/stable/

