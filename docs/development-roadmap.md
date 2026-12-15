# NetLab — Development Roadmap

**Target duration:** 3 weeks, with a fourth week available for testing and polish.

**Working allocation:** Approximately 3 hours per day, six productive days per week.

## Week 1 — Home Lab foundation

### Goals
- Verify hardware virtualization support.
- Install WSL2 and Ubuntu.
- Install Docker Engine and Docker Compose inside Ubuntu.
- Deploy at least two lightweight services.
- Verify local client-server communication.
- Test access from another LAN device if feasible.

### Deliverables
- Reproducible Home Lab setup notes.
- Docker Compose configuration.
- At least two running network-accessible services.
- Basic network topology diagram.
- Screenshots or command output proving connectivity.

### Exit criteria
A service hosted in the Home Lab can be reached through its configured address and port, and its behaviour can be tested when stopped and restarted.

## Week 2 — NetScope monitoring and storage

### Goals
- Define monitored targets and observation schema.
- Implement TCP connection checks with timeouts.
- Implement HTTP/HTTPS checks.
- Record timestamps, outcomes, latency, status codes, and errors.
- Persist observations in SQLite.
- Add a repeatable collection scheduler.

### Deliverables
- Working monitoring engine.
- SQLite database and schema.
- Unit tests for successful, failed, and timed-out checks.
- Sample measurement history.

### Exit criteria
NetScope can monitor the Home Lab targets repeatedly and persist usable observations.

## Week 3 — Analytics, dashboard, and integration

### Goals
- Display current service status.
- Display historical latency and availability.
- Add summary statistics such as median and p95 latency where sample size permits.
- Implement one explainable anomaly rule.
- Explain flagged measurements in the interface.
- Integrate the dashboard with the collector and database.

### Deliverables
- Integrated NetScope MVP.
- Historical charts or tables.
- Anomaly explanation.
- Demonstration workflow.

### Exit criteria
The system can show normal operation, detect a controlled service failure, record recovery, and flag a deliberately introduced unusual latency measurement.

## Week 4 — Optional validation and polish
Only begin this phase if the Week 3 MVP is complete.
- Repeat tests and fix defects.
- Evaluate detection delay and false positives on controlled scenarios.
- Improve documentation and setup instructions.
- Add screenshots and final architecture diagrams.
- Prepare the course presentation and demonstration script.

## Scope-control rules
1. Do not add a new service unless it supports a specific networking demonstration.
2. Do not add machine learning merely for novelty.
3. Do not let optional ICMP work delay TCP/HTTP monitoring.
4. Do not begin advanced dashboard styling before measurements are reliable.
5. Freeze MVP features at the end of Week 2.
