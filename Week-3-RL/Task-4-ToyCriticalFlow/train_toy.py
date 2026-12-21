import sys
sys.path.append("given")
import numpy as np
import torch
import torch.nn as nn
import matplotlib.pyplot as plt
from critical_flow_env import CriticalFlowEnv, top_k_largest, random_k


class FlowScorer(nn.Module):
    def __init__(self, feat_dim=3, hidden=64):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(feat_dim, hidden), nn.ReLU(), nn.Linear(hidden, 1))

    def forward(self, feats):
        return self.net(feats).squeeze(-1)


def flow_features(env):
    # TODO
    raise NotImplementedError


def sample_k(scores, k):
    mask = torch.zeros_like(scores, dtype=torch.bool)
    chosen, logp = [], 0.0
    for _ in range(k):
        # TODO
        raise NotImplementedError
    return chosen, logp


def train(episodes=2000, lr=1e-3, seed=0):
    torch.manual_seed(seed)
    env = CriticalFlowEnv()
    scorer = FlowScorer()
    opt = torch.optim.Adam(scorer.parameters(), lr=lr)
    baseline, history = 0.0, []
    for ep in range(episodes):
        env.reset(seed=seed + ep)
        scores = scorer(flow_features(env))
        idx, logp = sample_k(scores, env.k)
        _, reward, *_ = env.step(np.array(idx))
        # TODO
        history.append(reward)
    return scorer, history


if __name__ == "__main__":
    scorer, history = train()
    # TODO
