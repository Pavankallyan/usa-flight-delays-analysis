"""Rank origin airports in the bundled 100k-row sample by delay rate.

Prints the busiest origins, the most and least delay-prone busy airports
(1,000+ flights in the sample, so the rates are not small-sample noise),
and each delay cause's share of total attributed delay minutes.

Run from the repo root:

    python examples/airport_report.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import analysis as a

MIN_BUSY_FLIGHTS = 1000


def print_airports(title, stats) -> None:
    print(title)
    for airport, row in stats.iterrows():
        print(
            f"  {airport:<4} {int(row['flights']):>6,} flights, "
            f"cancelled {row['cancelled_rate']:.1%}, "
            f"delayed {row['delayed_rate']:.1%}, "
            f"mean {row['mean_delay_minutes']:+.1f} min"
        )
    print()


def main() -> None:
    df = a.load_sample()
    stats = a.airport_stats(df)
    busy = a.airport_stats(df, min_flights=MIN_BUSY_FLIGHTS)

    print(f"Origin airports in sample: {len(stats)}")
    print(f"Busy airports ({MIN_BUSY_FLIGHTS:,}+ flights): {len(busy)}")
    print()

    print_airports("Busiest origin airports:", stats.head(5))
    print_airports(
        "Most delay-prone busy airports:",
        busy.sort_values("delayed_rate", ascending=False).head(5),
    )
    print_airports(
        "Least delay-prone busy airports:",
        busy.sort_values("delayed_rate").head(5),
    )

    print("Share of attributed delay minutes by cause:")
    for cause, share in a.delay_cause_shares(df).items():
        print(f"  {cause:<20} {share:.1%}")


if __name__ == "__main__":
    main()
