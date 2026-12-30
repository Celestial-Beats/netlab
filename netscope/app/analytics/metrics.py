"""Historical performance metrics for NetScope."""

from collections import defaultdict
from math import ceil

from netscope.app.database.storage import get_connection


def percentile(values: list[float], percent: float) -> float | None:
    """Calculate a nearest-rank percentile."""
    if not values:
        return None

    ordered = sorted(values)
    index = max(0, ceil(percent / 100 * len(ordered)) - 1)
    return round(ordered[index], 2)


def get_analytics() -> dict:
    """Calculate historical health and latency metrics per target."""

    with get_connection() as connection:
        total = connection.execute(
            "SELECT COUNT(*) FROM observations"
        ).fetchone()[0]

        rows = connection.execute("""
            SELECT
                target, protocol, reachable, healthy,
                latency_ms, checked_at
            FROM observations
            ORDER BY target, protocol, id
        """).fetchall()

    groups = defaultdict(lambda: {
        "total_checks": 0,
        "healthy_checks": 0,
        "degraded_checks": 0,
        "unreachable_checks": 0,
        "latencies": [],
        "first_observed": None,
        "last_observed": None,
    })

    for row in rows:
        key = (row["target"], row["protocol"])
        item = groups[key]

        item["total_checks"] += 1

        if row["reachable"] and row["healthy"]:
            item["healthy_checks"] += 1
        elif row["reachable"]:
            item["degraded_checks"] += 1
        else:
            item["unreachable_checks"] += 1

        # Failed connections are excluded from response-latency statistics.
        if row["reachable"] and row["latency_ms"] is not None:
            item["latencies"].append(float(row["latency_ms"]))

        item["first_observed"] = (
            item["first_observed"] or row["checked_at"]
        )
        item["last_observed"] = row["checked_at"]

    targets = []

    for (target, protocol), item in sorted(groups.items()):
        count = item["total_checks"]
        reachable = count - item["unreachable_checks"]
        latencies = item["latencies"]

        targets.append({
            "target": target,
            "protocol": protocol,
            "total_checks": count,
            "healthy_checks": item["healthy_checks"],
            "degraded_checks": item["degraded_checks"],
            "unreachable_checks": item["unreachable_checks"],
            "reachability_rate_pct": round(
                reachable / count * 100, 2
            ),
            "health_rate_pct": round(
                item["healthy_checks"] / count * 100, 2
            ),
            "latency_ms": {
                "sample_count": len(latencies),
                "average": round(sum(latencies) / len(latencies), 2)
                    if latencies else None,
                "minimum": round(min(latencies), 2)
                    if latencies else None,
                "p95": percentile(latencies, 95),
                "maximum": round(max(latencies), 2)
                    if latencies else None,
            },
            "first_observed": item["first_observed"],
            "last_observed": item["last_observed"],
        })

    return {
        "total_observations": total,
        "targets": targets,
    }
