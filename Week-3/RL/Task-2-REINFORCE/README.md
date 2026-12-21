# Task 2 - REINFORCE
You'll implement policy gradients from scratch in PyTorch and see why a baseline matters for variance.

Open `reinforce.py` and fill in the TODOs:
1. Use the provided MLP policy on `CartPole-v1` and write `returns_to_go`.
2. Implement the REINFORCE update:
   `loss = -(log_prob * (G - baseline)).mean() - ent_coef * entropy.mean()`
   (keep `ent_coef = 0.0` for the main run; try `0.01` afterward to see what an entropy bonus does).
3. Run both versions—no baseline and moving-average baseline—across 3 seeds (`0, 1, 2`).
4. Plot the mean reward curves for both on the same figure (episode on x-axis, return on y-axis).

**Done when:** both curves are plotted, the baseline version is noticeably smoother or faster, and CartPole average return is above 150 by the end of training.
