# NetLab — Computer Networks Mapping

This document maps project features to the networking concepts they demonstrate. The final report should describe only concepts actually implemented and tested.

| Networking concept | NetLab implementation / demonstration |
|---|---|
| Client-server architecture | A browser or NetScope client requests a service hosted in the Home Lab. |
| LAN | Access a hosted service from another device on the same local network. |
| IPv4 addressing | Use loopback and private LAN addresses to reach services. |
| Ports and sockets | Connect to specific TCP service ports. |
| TCP | Establish a TCP connection and observe success, refusal, or timeout. |
| HTTP/HTTPS | Send application-layer requests and inspect status codes and response times. |
| DNS | Optional hostname-resolution checks or local name resolution if configured. |
| Routing and NAT | Explain how LAN traffic reaches the host and how the router handles internet-bound traffic. |
| Firewalls | Demonstrate how host firewall rules affect reachability; do not weaken security broadly. |
| Reverse proxy | Optional routing of requests to multiple hosted services through one entry point. |
| ICMP | Optional echo-request/reply checks and packet-loss estimates. |
| Monitoring and measurement | Repeated probes create a time series of availability and performance observations. |

## Important distinctions
- `127.0.0.1` is the loopback address. It refers to the local machine or network namespace in which the client runs.
- A private LAN address identifies a host/interface within the local network; it is not automatically reachable from the public internet.
- A TCP connection test checks transport-level reachability, not application correctness.
- An HTTP health check tests an application-layer endpoint.
- HTTP response time is not identical to propagation delay or pure network latency.
- Packet loss should only be reported when an appropriate probe method and measurement window are defined.

## Suggested live demonstrations
1. Access a hosted HTTP service through loopback.
2. Access the same service from another LAN device, if LAN exposure is configured.
3. Stop a hosted service and show TCP/HTTP checks failing.
4. Restart the service and show recovery in NetScope.
5. Introduce a controlled delay in a test endpoint and show the latency history changing.
6. Explain how a firewall rule or incorrect port affects a connection attempt.

For each demonstration, record the test setup, expected result, observed result, and a screenshot or measurement excerpt.
