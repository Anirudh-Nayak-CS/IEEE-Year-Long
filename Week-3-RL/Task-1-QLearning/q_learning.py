import numpy as np
import gymnasium as gym
import matplotlib.pyplot as plt

SEED = 0
rng = np.random.default_rng(SEED)


class GridWorld:
    MOVES = {0: (-1, 0), 1: (1, 0), 2: (0, -1), 3: (0, 1)}

    def __init__(self, size=5, max_steps=50):
        self.size, self.max_steps = size, max_steps

    def reset(self):
        self.pos, self.t = (0, 0), 0
        return self.pos

    def step(self, action):
        # TODO
        raise NotImplementedError


def random_agent(episodes=100):
    env = GridWorld()
    # TODO
    raise NotImplementedError


def train(episodes=1000, alpha=0.1, gamma=0.99, eps_start=1.0, eps_end=0.01):
    env = gym.make("FrozenLake-v1", is_slippery=False)
    Q = np.zeros((env.observation_space.n, env.action_space.n))
    rewards = []
    for ep in range(episodes):
        eps = eps_start  # TODO
        s, _ = env.reset(seed=SEED + ep)
        done, total = False, 0.0
        while not done:
            # TODO
            raise NotImplementedError
        rewards.append(total)
    return Q, rewards


def test(Q, episodes=10):
    # TODO
    raise NotImplementedError


def plot(Q, rewards, window=50):
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    random_agent()
    Q, rewards = train()
    plot(Q, rewards)
    print("test success rate:", test(Q))
