import gymnasium as gym
import numpy as np
import matplotlib.pyplot as plt
from stable_baselines3 import PPO
from stable_baselines3.common.monitor import Monitor


def random_agent_average(episodes=20):
    env = gym.make("CartPole-v1")
    # TODO
    raise NotImplementedError


env = Monitor(gym.make("CartPole-v1"))
model = PPO("MlpPolicy", env, seed=0, verbose=0)
model.learn(total_timesteps=50_000)

ep_returns = env.get_episode_rewards()
ep_steps = np.cumsum(env.get_episode_lengths())

# TODO
