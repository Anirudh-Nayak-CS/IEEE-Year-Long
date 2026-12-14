# Week 2 — Docker and NS-3 Integration

### Important: (Read this!)

This task is primarly based off a "SEI" Blog we found from Carnegie Mellon. (First link in resources) \
We request you go through the blog as your main source of reference. This task goes deep into the heart of Linux Kernel networking, which is extremely fundamental to how networks are deployed in the real world, make sure you take your time fully and understand.

Initially, we did not include these concepts in our proposal document, but we feel this is essential as we are moving from simulations to actual real world implementations.

**This week's objective**: Learn the Docker basics, then run real application traffic through an NS-3 simulated network using the SEI tutorial as the reference.

Happy Learning :)

## Goal

Use Docker Compose to bring up two endpoint containers and an NS-3 simulation container. Send traffic between the endpoints through the simulated network and document how the setup works.

```text
application container  <--> tap/bridge <--> NS-3 simulated link <--> tap/bridge <--> application container
```

The endpoint applications run as ordinary Linux processes in containers. TapBridge connects their packets to the NS-3 simulation, where the network path is simulated.

## Resources

- [SEI: How to Use Docker and NS-3 to Create Realistic Network Simulations](https://www.sei.cmu.edu/blog/how-to-use-docker-and-ns-3-to-create-realistic-network-simulations/)
- [SEI tutorial source repository](https://github.com/alejandrogomez314/network-simulator)
- [Docker Get Started](https://docs.docker.com/get-started/)
- [Docker Compose quickstart](https://docs.docker.com/compose/gettingstarted/)
- [NS-3 official tutorial](https://www.nsnam.org/docs/tutorial/html/)
- [NS-3 TapBridge model](https://www2.nsnam.org/docs/models/html/tap.html)

## Part 1 — Learn Docker

Complete the Docker getting-started material and be able to explain these terms in your own words:

- image and container
- Dockerfile and image build
- port mapping, bind mount, and volume
- Docker Compose service and network
- container lifecycle and logs

Then complete these hands-on tasks:

1. Run `hello-world`, then run a small web-server container and view it from your host browser.
2. Build one small image from a Dockerfile. Change a file in the project, rebuild, and explain what changed.
3. Use a bind mount to make a host-side file visible inside the container.
4. Define a small multi-service setup with Docker Compose. Start it, inspect its logs/status, and stop and remove it.
5. Save the commands and a short explanation of what each command did.

Use the official Docker installation instructions for your operating system. The project environment from Week 0 uses Ubuntu; if you use another OS, record it because host networking and Tap devices behave differently across operating systems.

## Part 2 — Understand the SEI setup

Read the SEI article and inspect its linked repository before running the integration. In your notes, identify:

- which Compose services are the two endpoints and which service runs NS-3;
- where the NS-3 C++ scenario is mounted into the NS-3 source tree;
- how Tap devices, Linux bridges, and `veth` pairs connect endpoint traffic to TapBridge;
- which commands start the setup and which commands tear it down;
- which host networking permissions/devices the setup needs.

Start with the repository's simple `hello-world-scenario.yaml` Compose example to confirm Docker Compose works. Then follow its documented setup script for the TapBridge scenario. Keep the upstream repository's license and attribution if you copy or adapt any files into the project repository.

The integration uses host-level networking features and elevated network permissions. Run it only in your development environment, inspect the setup and teardown scripts before running them, and use the provided teardown procedure when finished.

## Part 3 — Build and demonstrate the integration

Use the SEI repository as the reference implementation. Get the two endpoint containers to exchange traffic through the NS-3 simulated network. At minimum:

1. Start the Compose services and the TapBridge setup.
2. Run a connectivity check between the endpoints (for example, `ping`).
3. Run one real application-level traffic test, such as a small UDP or TCP transfer, through the simulated path.
4. Change one NS-3 link property (capacity or delay), rerun the experiment, and describe an observable effect or explain why the chosen traffic test does not show one.
5. Stop the experiment and confirm that its containers and host networking interfaces are cleaned up.

Record the exact commands, software versions, any fixes needed to make the reference code work, and the observed output. The SEI example uses a specific older NS-3 environment, so note version or build compatibility issues instead of silently changing versions.

## NS-3 catch-up path

If the Week 1 exercise is incomplete or the NS-3 code is still unclear, finish this path before attempting TapBridge. Do not skip the Docker learning tasks while catching up.

You should be able to explain and run a small scenario that:

- creates nodes and connects them with network devices and channels;
- assigns IP addresses and installs routing;
- sends UDP traffic from an application and receives it at a sink;
- changes a link rate or delay and runs again;
- reads at least one measurement (received bytes/goodput or link throughput) and explains what it measures.

Use the Week 1 starter and its TODOs, then review the corresponding sections of the official NS-3 tutorial. Keep your working scenario and a short explanation of the node, device, address, application, and measurement code in your submission. Once this minimum path works, return to Part 2 and continue the Docker + TapBridge integration.

## Team workflow

All three mentees should complete Part 1. For the integration, split the first investigation across three roles, then review the whole setup together:

- **Docker role:** Dockerfile/image, Compose services, mounts, and lifecycle commands.
- **NS-3 role:** TapBridge scenario, link configuration, and how packets enter/leave the simulation.
- **Networking role:** bridges, `veth` pairs, addressing, connectivity checks, and cleanup.

Rotate roles while debugging so every mentee can explain the full packet path. Commit the final working setup and notes to the shared `week2` branch.

## Deliverables

- Docker notes with the required concepts and commands.
- Compose configuration and NS-3 scenario used for the integration, or a link to the pinned upstream revision plus the team's own changes.
- A short runbook with setup, run, and teardown commands.
- Evidence of endpoint connectivity and the application traffic test.
- A before/after comparison for the changed link property, with a brief explanation.
- A troubleshooting note listing environment/version details and any fixes.
- If using the NS-3 catch-up path: the working Week 1 scenario and its explanation.
- A brief individual note from each mentee explaining the packet path and their role.

Do not commit Docker images, containers, downloaded NS-3 source trees, build directories, or generated artifacts. Keep the repository to source, configuration, scripts, and concise results.
