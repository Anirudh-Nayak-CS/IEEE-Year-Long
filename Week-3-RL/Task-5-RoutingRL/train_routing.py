import sys
sys.path.append("given")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
from routing_env import RoutingEnv
from policy import FlowScorer, flow_features, sample_k

TRAIN_SEEDS = range(0, 1000)
TEST_SEEDS = range(10_000, 10_100)


def train(env, seeds, lr=1e-3, seed=0):
    torch.manual_seed(seed)
    scorer = FlowScorer()
    opt = torch.optim.Adam(scorer.parameters(), lr=lr)
    baseline, history = 0.0, []
    for s in seeds:
        env.reset(seed=s)
        idx, logp = sample_k(scorer(flow_features(env)), env.k)
        _, reward, *_ = env.step(idx)
        # TODO
        history.append(reward)
    return scorer, history


def evaluate(method, env, seeds, scorer=None):
    rows = []
    for s in seeds:
        env.reset(seed=s)
        # TODO
        rows.append({"method": method, "tm_id": s, "mlu": None, "rerouted_share": None})
    return rows


if __name__ == "__main__":
    env = RoutingEnv()
    # TODO
