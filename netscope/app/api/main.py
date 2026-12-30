"""FastAPI backend and dashboard for NetScope."""

import asyncio
import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from netscope.app.collectors.run_checks import collect_once
from netscope.app.analytics.metrics import get_analytics
from netscope.app.database.storage import (
    initialize_database,
    get_connection,
)


logger = logging.getLogger("netscope")
DASHBOARD_DIR = Path(__file__).resolve().parents[2] / "dashboard"
COLLECTION_INTERVAL = 30


async def collection_loop():
    """Run monitoring checks periodically without blocking the API."""

    while True:
        try:
            results = await asyncio.to_thread(collect_once)
            logger.info(
                "Collection completed: %d observations saved.",
                len(results),
            )
        except Exception:
            logger.exception("Monitoring collection failed.")

        await asyncio.sleep(COLLECTION_INTERVAL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()

    collector_task = asyncio.create_task(
        collection_loop(),
        name="netscope-collector",
    )

    logger.info("NetScope collector started.")

    try:
        yield
    finally:
        collector_task.cancel()

        try:
            await collector_task
        except asyncio.CancelledError:
            pass

        logger.info("NetScope collector stopped.")


app = FastAPI(
    title="NetScope API",
    description="Network monitoring and diagnostics backend",
    version="0.1.0",
    lifespan=lifespan,
)


def serialize_observation(row):
    item = dict(row)
    item["reachable"] = bool(item["reachable"])
    item["healthy"] = bool(item["healthy"])
    return item


@app.get("/", include_in_schema=False)
def dashboard_home():
    return RedirectResponse(url="/dashboard/")


@app.get("/health")
def health():
    return {
        "service": "NetScope API",
        "status": "running",
    }


@app.get("/api/summary")
def summary():
    with get_connection() as connection:
        total = connection.execute(
            "SELECT COUNT(*) FROM observations"
        ).fetchone()[0]

        latest = connection.execute("""
            SELECT
                COUNT(*) AS monitored_targets,
                SUM(reachable = 1 AND healthy = 1) AS healthy,
                SUM(reachable = 1 AND healthy = 0) AS unhealthy,
                SUM(reachable = 0) AS unreachable
            FROM (
                SELECT *
                FROM observations
                WHERE id IN (
                    SELECT MAX(id)
                    FROM observations
                    GROUP BY target
                )
            )
        """).fetchone()

    return {
        "monitored_targets": latest["monitored_targets"] or 0,
        "healthy": latest["healthy"] or 0,
        "unhealthy": latest["unhealthy"] or 0,
        "unreachable": latest["unreachable"] or 0,
        "total_observations": total,
    }


@app.get("/api/targets")
def targets():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM observations
            WHERE id IN (
                SELECT MAX(id)
                FROM observations
                GROUP BY target
            )
            ORDER BY target
        """).fetchall()

    return [serialize_observation(row) for row in rows]


@app.get("/api/analytics")
def analytics():
    return get_analytics()


@app.get("/api/observations")
def observations(
    limit: int = Query(default=50, ge=1, le=500),
    target: str | None = None,
):
    with get_connection() as connection:
        if target:
            rows = connection.execute("""
                SELECT *
                FROM observations
                WHERE target = ?
                ORDER BY id DESC
                LIMIT ?
            """, (target, limit)).fetchall()
        else:
            rows = connection.execute("""
                SELECT *
                FROM observations
                ORDER BY id DESC
                LIMIT ?
            """, (limit,)).fetchall()

    items = [serialize_observation(row) for row in rows]

    return {
        "count": len(items),
        "items": items,
    }


app.mount(
    "/dashboard",
    StaticFiles(directory=str(DASHBOARD_DIR), html=True),
    name="dashboard",
)
