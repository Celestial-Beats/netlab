# NetLab

**NetLab — Intelligent Self-Hosted Network Monitoring & Diagnostics Platform**

NetLab is a compact, self-hosted network environment paired with a custom monitoring and diagnostics application called **NetScope**. The Home Lab provides the services and network environment; NetScope measures their reachability and performance, stores observations, and helps explain unusual behaviour.

The project is being developed as a Computer Networks course project, while also demonstrating practical backend engineering, systems integration, time-series data collection, and explainable analytics.

## Project components

### 1. Home Lab infrastructure

A lightweight environment hosted on a Windows 11 laptop using WSL2, Ubuntu, Docker Engine, and Docker Compose.

It will host a small set of services that can be reached and tested locally and, where configured, by other devices on the same LAN.

### 2. NetScope

A Python-based monitoring and diagnostics application that will:

- perform TCP connectivity checks;
- perform HTTP/HTTPS health checks;
- measure connection and response latency;
- optionally perform ICMP checks where the host environment permits;
- record timestamped measurements in SQLite;
- summarize availability and historical performance;
- flag unusual measurements using simple, explainable statistical rules;
- present current and historical results in a dashboard.

## Initial architecture

```text
                 Other LAN clients (optional)
                           |
                           | Wi-Fi / Ethernet
                           |
                    Home Wi-Fi router
                           |
                 Windows 11 host laptop
                           |
                      WSL2 / Ubuntu
                           |
                    Docker Engine
                           |
              +------------+------------+
              |                         |
        Lab services                NetScope
        (HTTP / TCP)           (Python monitoring)
              |                         |
              +---- monitored by -------+
                                        |
                                  SQLite database
                                        |
                                  Web dashboard
```

The first implementation runs on one physical laptop. Other LAN clients may be added to the demonstration, but multi-machine deployment is not required for the MVP.

## Planned technology stack

| Area | Initial choice |
|---|---|
| Host operating system | Windows 11 |
| Linux environment | WSL2 + Ubuntu |
| Service deployment | Docker Engine + Docker Compose |
| Monitoring and diagnostics | Python |
| HTTP checks / API | FastAPI and HTTPX |
| Scheduling | APScheduler or a lightweight asyncio scheduler |
| Storage | SQLite |
| Dashboard | FastAPI templates + HTML/CSS/JavaScript |
| Charts | Chart.js or an equivalent lightweight option |
| Analysis | Python, NumPy; Pandas only if useful |
| Version control | Git + GitHub |

Technology choices remain subject to the architecture review in `docs/architecture.md`.

## MVP scope

The three-week MVP is expected to include:

1. A working Home Lab with at least two lightweight, network-accessible services.
2. A NetScope monitoring engine with TCP and HTTP checks.
3. Timestamped measurements persisted in SQLite.
4. A dashboard showing current status and historical latency/availability.
5. At least one explainable anomaly rule.
6. A controlled evaluation demonstrating normal operation, service failure, and recovery.

ICMP/packet-loss measurement is a stretch feature because raw ICMP access and permissions differ across environments. It should not block the core TCP/HTTP MVP.

## Development schedule

| Period | Milestone |
|---|---|
| Week 1 | Home Lab foundation, hosted services, and network access |
| Week 2 | NetScope probes, collection, and SQLite persistence |
| Week 3 | Historical analysis, anomaly detection, dashboard, and integration |
| Week 4 (optional) | Testing, evaluation, documentation, and presentation polish |

## Repository layout

```text
netlab/
├── README.md
├── docs/
│   ├── project-proposal.md
│   ├── architecture.md
│   ├── networking-concepts.md
│   ├── development-roadmap.md
│   └── evaluation.md
├── homelab/
├── netscope/
└── .gitignore
```

The implementation structure inside `homelab/` and `netscope/` will be added as the design is finalized.

## Hardware constraints

The initial target is an ASUS TUF Gaming A17 with a Ryzen 5 4600H, 8 GB DDR4 RAM, GTX 1650 4 GB, and a 512 GB NVMe SSD. The project will prioritize lightweight services and avoid heavyweight virtual machines or unnecessary always-on applications.

## Current status

**Planning and repository setup.** No Home Lab services or NetScope monitoring components have been installed or implemented yet.

See the `docs/` directory for the proposal, architecture, networking mapping, roadmap, and evaluation plan.
