"""Week 13: a short rail, then a very long one."""  # noqa: N999

import sys

from kitchen.orders import make_orders
from kitchen.rail import (
    build_rail,
    print_rail_backwards,
    rail_length,
    rail_length_loop,
)


def main() -> None:
    short_rail = build_rail(make_orders(4))
    print("Short rail length:", rail_length(short_rail))
    print("Backwards:")
    print_rail_backwards(short_rail)

    long_rail = build_rail(make_orders(5_000))
    print("Long rail, loop version:", rail_length_loop(long_rail))
    try:
        print("Long rail, recursive version:", rail_length(long_rail))
    except RecursionError:
        print("Long rail, recursive version: RecursionError")

    sys.setrecursionlimit(20_000)
    print("Recursive version, limit raised:", rail_length(long_rail))


if __name__ == "__main__":
    main()
