# NetLab — Initial Architecture

**Status:** Proposed baseline; validate during the first development milestone.

## 1. Architectural overview
NetLab has two cooperating parts:
- **Home Lab:** hosts the network services that provide realistic monitoring targets.
- **NetScope:** probes those services, stores observations, computes summaries, and displays diagnostics.

The first version runs on one physical laptop. Other devices may access selected services over the same LAN when configured, but multi-machine deployment is not required for the MVP.

## 2. Logical architecture
```text
Windows 11
└── WSL2
    └── Ubuntu
        ├── Docker Engine
        │   └── Docker Compose
        │       ├── Lightweight HTTP service A
        │       └── Lightweight HTTP/API service B
        │
        └── NetScope
            ├── Target configuration
            ├── TCP probe
            ├── HTTP/HTTPS probe
            ├── Optional ICMP probe
            ├── Scheduler / collection loop
            ├── Metrics and anomaly analysis
            ├── SQLite repository
            └── FastAPI dashboard/API
```

NetScope may run directly inside Ubuntu during early development rather than in a container. This avoids adding unnecessary container overhead while the monitoring application is being built.

## 3. NetScope data flow
1. Load configured monitoring targets and check intervals.
2. A scheduler triggers the appropriate probe.
3. The TCP probe attempts a connection to the target host and port.
4. The HTTP probe sends a request and records the status code and elapsed time.
5. The collector normalizes the result into a common observation structure.
6. The observation is written to SQLite with a timestamp.
7. Analytics query recent and historical observations.
8. The dashboard displays current status, latency history, availability, and anomaly explanations.

## 4. Initial data model
| Field | Purpose |
|---|---|
| `id` | Unique observation identifier |
| `target_id` | Target being checked |
| `checked_at` | Timestamp of the check |
| `check_type` | TCP, HTTP, or ICMP |
| `success` | Whether the check met its success condition |
| `latency_ms` | Measured elapsed time, when available |
| `status_code` | HTTP response status, when applicable |
| `error` | Short failure reason, when applicable |

A separate target table can store the target name, hostname/IP, port, URL, check type, interval, and enabled state. The exact schema will be finalized before implementation.

## 5. Probe semantics

### TCP connectivity check
Attempt to establish a TCP connection to a configured host and port within a timeout. This verifies that a TCP connection can be established. It does **not** prove that the application behind the port is healthy or returning correct content.

### HTTP/HTTPS check
Send an HTTP request to a configured URL and record the expected-status result, HTTP status code, elapsed request time, and any timeout or connection error.

### ICMP check (optional)
Send echo requests and record replies and timeouts. Packet-loss estimates require multiple probes over a defined observation window. ICMP may be restricted by operating-system permissions, firewall rules, or the environment, so it is not a core MVP dependency.

## 6. Measurement definitions
- **TCP connect latency:** elapsed time from starting a connection attempt until the connection succeeds or fails.
- **HTTP response time:** elapsed time for the request/response operation as measured by the client.
- **Availability over a window:** successful checks divided by all valid checks in that window, multiplied by 100.
- **Packet loss:** unanswered ICMP probes divided by probes sent, multiplied by 100; only report this when ICMP measurements are implemented.

Do not label HTTP response time as pure network latency: it can include server processing and other overhead.

## 7. Anomaly detection
Use a simple, explainable baseline rather than a black-box machine-learning model. A suitable first method is a rolling median and median absolute deviation (MAD) over recent successful latency measurements. Flag a measurement when it exceeds a documented threshold relative to the baseline, provided enough prior samples are available.

The dashboard should show why a point was flagged, the baseline window, and the threshold. A service outage should be reported as an availability failure, not mislabeled as a latency anomaly.

## 8. Resource and security constraints
- Keep the number of containers small.
- Avoid heavyweight services such as full personal-cloud or media stacks in the initial course MVP.
- Bind services to localhost by default; expose to the LAN only when needed for a demonstration.
- Do not configure router port forwarding or expose the lab to the public internet for the MVP.
- Use non-privileged ports where practical.
- Do not store credentials or secrets in Git.
- Apply timeouts to every network probe so a target cannot stall the collection loop.

## 9. Decisions to validate
- Exact lightweight services to host.
- Whether NetScope runs natively in Ubuntu or in a container.
- Monitoring interval and timeout defaults.
- Dashboard implementation details.
- Whether ICMP is feasible in the selected WSL2 environment.
- How LAN access will work with the chosen WSL2 networking configuration.
