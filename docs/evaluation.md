# NetLab — Testing and Evaluation Plan

## 1. Evaluation objective
Evaluate whether NetScope can reliably observe the reachability and response behaviour of services hosted by the Home Lab, preserve measurements, and communicate useful diagnostics.

## 2. Core test scenarios
| ID | Scenario | Expected result |
|---|---|---|
| T01 | Target service is running | TCP and/or HTTP check succeeds. |
| T02 | Target service is stopped | Connection failure or HTTP failure is recorded. |
| T03 | Target service is restarted | Checks return to success and recovery is visible. |
| T04 | Target port is incorrect | TCP connection fails or times out. |
| T05 | HTTP endpoint returns an error status | Status code is recorded and health policy is applied. |
| T06 | Endpoint introduces controlled delay | Increased response time appears in history. |
| T07 | Target does not respond before timeout | Timeout is recorded without blocking later checks. |
| T08 | Application restarts | Previously stored SQLite observations remain available. |

## 3. Metrics to report
- **Check success rate:** successful checks / total checks.
- **Availability percentage:** successful checks divided by all valid checks in the selected time window, multiplied by 100.
- **Median latency:** middle value of measured successful-check latencies.
- **p95 latency:** 95th percentile, when enough samples are available.
- **Failure count:** number of unsuccessful checks in the selected window.
- **Detection delay:** time between a controlled failure beginning and NetScope recording it.
- **Recovery delay:** time between service recovery and NetScope recording a successful check.
- **Anomaly false positives:** flagged normal observations divided by normal observations in a labeled test set, if a suitable test set is collected.

Always state the observation window and sample count alongside summary metrics.

## 4. Anomaly evaluation
Use a controlled endpoint that can return a normal response and a deliberately delayed response.
1. Collect a baseline of normal response times.
2. Introduce a known delay.
3. Observe whether the documented statistical rule flags the measurement.
4. Restore normal behaviour.
5. Check whether the system returns to the baseline range.
6. Record any false positives and explain the limitations.

A statistical flag indicates an unusual measurement relative to the chosen baseline. It does not, by itself, identify the root cause.

## 5. Evidence to retain
- Network topology diagram.
- Service configuration and ports.
- Successful TCP and HTTP check output.
- Failure and recovery observations.
- SQLite sample rows.
- Historical latency visualization.
- Anomaly example with its baseline and threshold.
- Test environment, date, duration, and sample counts.

## 6. Limitations to acknowledge
- Results depend on the host, LAN, firewall, WSL2 networking mode, and target load.
- A local test does not represent internet-wide network performance.
- TCP success does not guarantee application health.
- HTTP response time includes more than network transit time.
- Small samples produce unstable percentiles and anomaly baselines.
- ICMP may be blocked or restricted and should not be treated as the only measure of availability.
