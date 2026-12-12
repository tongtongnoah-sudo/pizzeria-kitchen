"""Week 14: the same quicksort on two orderings of the same 500 orders."""

import random

from kitchen.orders import Order, make_orders
from kitchen.sorting import quicksort_by_minute, quicksort_depth
from kitchen.timing import best_time


def report(label: str, orders: list[Order]) -> None:
    depth = quicksort_depth(orders)
    seconds = best_time(lambda: quicksort_by_minute(orders), number=5)
    print(f"{label:<12} depth: {depth:>4}   time: {seconds * 1000:.2f} ms")


def main() -> None:
    morning_log = make_orders(500)  # Arrival order: already sorted by minute.
    shuffled = list(morning_log)
    random.Random(7).shuffle(shuffled)
    report("morning log", morning_log)
    report("shuffled", shuffled)


if __name__ == "__main__":
    main()
