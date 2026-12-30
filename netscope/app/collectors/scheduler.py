"""Periodic scheduler for NetScope monitoring."""

import argparse
import time

from netscope.app.collectors.run_checks import collect_once


def main():
    parser = argparse.ArgumentParser(
        description="Run NetScope checks periodically."
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=30,
        help="Seconds between collection cycles (default: 30).",
    )
    args = parser.parse_args()

    if args.interval <= 0:
        parser.error("Interval must be greater than zero.")

    print(f"NetScope scheduler started. Interval: {args.interval}s")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            started = time.monotonic()

            try:
                collect_once()
            except Exception:
                print("Collection cycle failed:")
                import traceback
                traceback.print_exc()

            elapsed = time.monotonic() - started
            wait = max(0, args.interval - elapsed)

            print(f"\nNext collection in {wait:.1f} seconds.")
            time.sleep(wait)

    except KeyboardInterrupt:
        print("\nNetScope scheduler stopped.")


if __name__ == "__main__":
    main()
