"""SQLite storage for NetScope probe observations."""

import sqlite3

from pathlib import Path
from dataclasses import asdict
from typing import Iterable

from netscope.app.monitors.probes import ProbeResult


DATABASE_DIR = Path(__file__).resolve().parents[2] / "data"
DATABASE_PATH = DATABASE_DIR / "observations.db"


def get_connection() -> sqlite3.Connection:
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database() -> None:
    """Create the observations table and its index if needed."""

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS observations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target TEXT NOT NULL,
                protocol TEXT NOT NULL,
                reachable INTEGER NOT NULL,
                healthy INTEGER NOT NULL,
                latency_ms REAL,
                status_code INTEGER,
                error TEXT,
                checked_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_observations_target_time
            ON observations(target, checked_at)
        """)


def save_results(results: Iterable[ProbeResult]) -> int:
    """Store a collection of probe results and return the number saved."""

    records = []

    for result in results:
        record = asdict(result)
        record["reachable"] = int(result.reachable)
        record["healthy"] = int(result.healthy)

        records.append((
            record["target"],
            record["protocol"],
            record["reachable"],
            record["healthy"],
            record["latency_ms"],
            record["status_code"],
            record["error"],
            record["checked_at"],
        ))

    if not records:
        return 0

    with get_connection() as connection:
        connection.executemany("""
            INSERT INTO observations (
                target, protocol, reachable, healthy,
                latency_ms, status_code, error, checked_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, records)

    return len(records)


def get_recent_observations(limit: int = 20) -> list[dict]:
    """Return the most recent observations."""

    if limit < 1:
        raise ValueError("Limit must be positive.")

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM observations
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

    return [dict(row) for row in rows]
