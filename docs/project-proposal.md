# NetLab — Project Proposal

## 1. Project title
**NetLab — Intelligent Self-Hosted Network Monitoring & Diagnostics Platform**

The title is provisional and may be revised as implementation and project identity become clearer.

## 2. Problem statement
A self-hosted environment can contain multiple network services that need to remain reachable and responsive. A service may be running but slow, unreachable on a particular port, returning an HTTP error, or intermittently unavailable. Manual checks provide little historical context and make performance changes difficult to identify.

NetLab addresses this through a small self-hosted environment and a purpose-built monitoring application. The Home Lab supplies real services to monitor; NetScope performs network checks, records observations, and presents historical diagnostics.

## 3. Proposed solution
NetLab consists of two integrated components.

### A. Home Lab infrastructure
- Establish a lightweight Linux environment on the Windows laptop using WSL2 and Ubuntu.
- Use Docker Engine and Docker Compose to deploy a small number of services.
- Expose selected services on local ports.
- Demonstrate access from the host and, where feasible, another device on the LAN.
- Provide a controlled environment for connectivity and failure testing.

### B. NetScope monitoring application
- Maintain a configurable list of monitored targets.
- Perform TCP connection checks and HTTP/HTTPS health checks.
- Measure connection time and HTTP response time separately where practical.
- Record timestamped results in SQLite.
- Calculate availability and summarize historical latency.
- Detect unusual measurements using transparent statistical rules.
- Present current and historical results through a dashboard.

ICMP echo checks and packet-loss estimates may be added if time and environment permissions allow.

## 4. Objectives
1. Build a functioning self-hosted environment with multiple network-accessible services.
2. Demonstrate client-server communication and practical networking concepts.
3. Implement repeatable TCP and HTTP monitoring probes.
4. Store and query timestamped monitoring observations.
5. Analyze latency and availability over time.
6. Implement at least one explainable anomaly-detection method.
7. Evaluate the system using controlled service failures and recovery tests.
8. Produce clear technical documentation and reproducible setup instructions.

## 5. Intended applications
- Monitor availability of self-hosted web applications and APIs.
- Check whether a service accepts TCP connections on its configured port.
- Observe HTTP status codes and response-time changes.
- Identify intermittent failures and unusual latency.
- Review historical service reliability.
- Demonstrate LAN client-server communication and service hosting.

## 6. Scope boundaries

### Essential MVP
- One host laptop running the Home Lab.
- At least two lightweight hosted services.
- TCP connectivity checks.
- HTTP/HTTPS health checks.
- Timestamped latency measurements.
- SQLite persistence.
- Current-status and historical dashboard.
- One explainable anomaly rule.
- Controlled testing and evaluation.

### Optional improvements, only if the MVP is stable
- ICMP reachability and packet-loss estimates.
- Configurable monitoring intervals and target management.
- DNS lookup checks.
- A reverse proxy and local service names.
- Export of measurement history to CSV.
- More detailed latency percentiles and availability summaries.

### Explicitly outside the current timeline
- Kubernetes or complex orchestration.
- Multi-node distributed monitoring.
- Publicly exposed production hosting.
- Full network intrusion detection or packet deep inspection.
- Machine-learning models requiring training datasets.
- Large media/cloud applications unrelated to the monitoring demonstration.
- Automatic remediation or configuration changes to monitored services.

## 7. Expected outcome
A working integrated project in which NetScope monitors services hosted by the Home Lab, persists observations, visualizes service health and historical performance, and identifies selected abnormal conditions. Evaluation will use repeatable normal, failure, and recovery scenarios.

## 8. Hardware and time constraints
The initial target is an ASUS TUF Gaming A17 with an AMD Ryzen 5 4600H, 8 GB DDR4 RAM, NVIDIA GTX 1650 4 GB, and a 512 GB NVMe SSD. The design should remain lightweight and fit an approximately three-week implementation window, with a fourth week reserved for polishing, testing, and documentation.
