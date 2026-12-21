import numpy as np
import gymnasium as gym
from gymnasium import spaces
from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env


class ToyGridEnv(gym.Env):
    def __init__(self, size=5, max_steps=50):
        super().__init__()
        self.size, self.max_steps = size, max_steps
        self.observation_space = spaces.Box(0, size - 1, shape=(2,), dtype=np.float32)
        self.action_space = spaces.Discrete(4)

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        # TODO
        raise NotImplementedError

    def step(self, action):
        # TODO
        raise NotImplementedError

    def render(self):
        pass


if __name__ == "__main__":
    env = ToyGridEnv()
    check_env(env)
    # TODO
