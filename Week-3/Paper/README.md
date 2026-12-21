# Week 3 — CFR-RL Paper Study

## Goal

Understand how CFR-RL selects a small set of critical flows and then reroutes them to reduce congestion. Connect the paper's design to the PacketPookie project, and identify which parts we can reuse or need to adapt.

## Learning resources

### Required paper

- Zhang, Ye, Guo, Yen, and Chao, [“CFR-RL: Traffic Engineering with Reinforcement Learning in SDN” (arXiv)](https://arxiv.org/abs/2004.11986). The arXiv page links to the full paper PDF. Read the whole paper once; on the second pass, focus on the system model, method, and evaluation.

- [RFC 2992: Analysis of an ECMP Algorithm](https://www.rfc-editor.org/rfc/rfc2992) — skim the sections on ECMP path selection and disruption. Week 1's [TE concepts notes](../../Week-1/TE-Concepts/README.md) already introduce ECMP, traffic matrices, and MLU.
- [RFC 7424: Optimizing Link Utilization](https://www.rfc-editor.org/rfc/rfc7424) — skim the motivation and use cases for reducing link-utilization imbalance.

### New concept to learn: the LP rerouting step

Week 3 , ML part  covers RL and policy gradients, but the paper's selected flows are routed by a linear program (LP). Review the idea of a **multi-commodity flow**: each flow is a commodity, candidate paths determine where its demand may go, and link-capacity constraints limit the total load. In CFR-RL, RL selects flows; the LP chooses how selected traffic is distributed over candidate paths while minimizing maximum link utilization (MLU).

- [SciPy `linprog` tutorial](https://docs.scipy.org/doc/scipy/tutorial/optimize.html#linear-programming-linprog) — focus on decision variables, objective, equality/inequality constraints, and bounds. No implementation is required for this reading task.

## Reading guide

As you read, trace one complete decision cycle:

1. What network and traffic information is available?
2. What does the policy observe, and how does it select critical flows?
3. What does the LP decide after selection?
4. How are performance and disturbance measured?
5. Which baselines and experiments support the paper's claims?

Keep the paper's method distinct from our proposal: PacketPookie plans a flow-level Python training model and NS-3 packet-level validation, and may use a simpler congestion-aware path choice. Note differences instead of assuming the paper implements our exact design.
