import itertools
import numpy as np
import networkx as nx
import gymnasium as gym
from gymnasium import spaces
from stable_baselines3.common.env_checker import check_env


def build_topology():
    G = nx.Graph()
    edges = [("R1", "R2"), ("R2", "R3"), ("R3", "R6"), ("R1", "R4"), ("R4", "R5"), ("R5", "R6")]
    for u, v in edges:
        G.add_edge(u, v, capacity=10.0)
    return G


def edge_key(u, v):
    return tuple(sorted((u, v)))


def ecmp_loads(G, flows):
    loads = {edge_key(u, v): 0.0 for u, v in G.edges}
    # TODO
    raise NotImplementedError


def mlu(G, loads):
    # TODO
    raise NotImplementedError


def candidate_paths(G, s, t, k=3):
    return list(itertools.islice(nx.shortest_simple_paths(G, s, t), k))


class RoutingEnv(gym.Env):
    def __init__(self, k=3, lam=0.1, n_flows=8):
        super().__init__()
        self.G = build_topology()
        self.k, self.lam = k, lam
        nodes = list(self.G.nodes)
        pairs = [(a, b) for a in nodes for b in nodes if a != b][:n_flows]
        rng = np.random.default_rng(0)
        self.flows = [(a, b, float(rng.uniform(1, 5))) for a, b in pairs]
        n_links = self.G.number_of_edges()
        self.observation_space = spaces.Box(0, np.inf, shape=(len(self.flows) + n_links,), dtype=np.float32)
        self.action_space = spaces.MultiDiscrete([len(self.flows)] * k)

    def _obs(self, loads):
        # TODO
        raise NotImplementedError

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        # TODO
        raise NotImplementedError

    def step(self, action):
        # TODO
        raise NotImplementedError


if __name__ == "__main__":
    check_env(RoutingEnv())
    # TODO
