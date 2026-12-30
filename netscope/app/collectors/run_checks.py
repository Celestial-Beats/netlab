"""Execute configured NetScope checks and persist their results."""

import json
from dataclasses import asdict

from netscope.app.monitors.probes import check_tcp, check_http
from netscope.app.database.storage import (
    initialize_database,
    save_results,
)


def collect_once():
    """Run one complete collection cycle and save its observations."""

    initialize_database()

    results = [
        check_tcp("127.0.0.1", 8080),
        check_tcp("127.0.0.1", 8000),
        check_tcp("127.0.0.1", 8999),
        check_http("http://127.0.0.1:8080"),
        check_http("http://127.0.0.1:8000/health"),
        check_http("http://127.0.0.1:8000/status/503"),
    ]

    saved = save_results(results)

    print(f"\nSaved {saved} observations to SQLite.")
    print(json.dumps(
        [asdict(result) for result in results],
        indent=2,
    ))

    return results


def main():
    collect_once()


if __name__ == "__main__":
    main()
