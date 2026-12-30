"""TCP and HTTP availability probes for NetScope."""

import json
import socket
import time

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


@dataclass
class ProbeResult:
    target: str
    protocol: str
    reachable: bool
    healthy: bool
    latency_ms: float | None
    status_code: int | None
    error: str | None
    checked_at: str


def timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def check_tcp(host: str, port: int, timeout: float = 3.0) -> ProbeResult:
    """Check whether a TCP connection can be established."""

    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero.")

    target = f"{host}:{port}"
    started = time.perf_counter()
    error = None

    try:
        with socket.create_connection((host, port), timeout=timeout):
            reachable = True
    except OSError as exc:
        reachable = False
        error = f"{type(exc).__name__}: {exc}"

    latency = round((time.perf_counter() - started) * 1000, 2)

    return ProbeResult(
        target=target,
        protocol="TCP",
        reachable=reachable,
        healthy=reachable,
        latency_ms=latency,
        status_code=None,
        error=error,
        checked_at=timestamp(),
    )


def check_http(
    url: str,
    timeout: float = 5.0,
    expected_status: tuple[int, int] = (200, 399),
) -> ProbeResult:
    """Check HTTP availability and whether the returned status is healthy."""

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Provide a valid HTTP or HTTPS URL.")
    if timeout <= 0:
        raise ValueError("Timeout must be greater than zero.")

    started = time.perf_counter()
    status_code = None
    error = None

    request = Request(
        url,
        headers={"User-Agent": "NetScope/0.1"},
        method="GET",
    )

    try:
        with urlopen(request, timeout=timeout) as response:
            status_code = response.status
            response.read()

    except HTTPError as exc:
        # An HTTP error response still proves the server was reachable.
        status_code = exc.code
        exc.read()

    except (URLError, OSError, TimeoutError, ValueError) as exc:
        error = f"{type(exc).__name__}: {exc}"

    latency = round((time.perf_counter() - started) * 1000, 2)
    reachable = status_code is not None

    healthy = (
        reachable
        and expected_status[0] <= status_code <= expected_status[1]
    )

    if reachable and not healthy:
        error = f"Unexpected HTTP status: {status_code}"

    return ProbeResult(
        target=url,
        protocol="HTTP",
        reachable=reachable,
        healthy=healthy,
        latency_ms=latency,
        status_code=status_code,
        error=error,
        checked_at=timestamp(),
    )


def run_demo() -> None:
    """Run probes against the local Home Lab services."""

    results = [
        check_tcp("127.0.0.1", 8080),
        check_tcp("127.0.0.1", 8000),
        check_tcp("127.0.0.1", 8999),
        check_http("http://127.0.0.1:8080"),
        check_http("http://127.0.0.1:8000/health"),
        check_http("http://127.0.0.1:8000/status/503"),
    ]

    print(json.dumps(
        [asdict(result) for result in results],
        indent=2,
    ))


if __name__ == "__main__":
    run_demo()
