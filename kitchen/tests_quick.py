"""Quick checks for the Kitchen Engine. Run: python -m kitchen.tests_quick"""

from kitchen.checks import has_duplicate_ids, item_counts
from kitchen.lookup import binary_lookup, find_order, first_order, linear_lookup
from kitchen.order_index import OrderIndex
from kitchen.orders import make_orders
from kitchen.rail import build_rail, rail_length, rail_total
from kitchen.recursive import (
    count_item,
    find_order_recursive,
    total_cents,
    total_cents_loop,
)
from kitchen.sorting import (
    priciest_order,
    quicksort_by_minute,
    quicksort_depth,
    selection_sort_by_total,
)

orders = make_orders(10)

# Week 10
assert first_order(orders).order_id == 1000
assert find_order(orders, 1005) == orders[5]
assert find_order(orders, -1) is None

print("Quick checks passed")

# Week 11
assert linear_lookup(orders, -1) == (None, 10)
assert binary_lookup(make_orders(100), 1099)[1] == 7
ranked, comparisons = selection_sort_by_total(orders)
totals = [order.total_cents for order in ranked]
assert comparisons == 45 and totals == sorted(totals)

# Week 12
assert total_cents(orders) == total_cents_loop(orders)
assert find_order_recursive(orders, 1005) == orders[5]
assert find_order_recursive(orders, -1) is None
assert count_item(make_orders(50), "veggie") == 14

# Week 13
rail = build_rail(make_orders(4))
assert rail_length(rail) == 4 and rail_total(rail) == 8043
assert rail_length(None) == 0 and rail_total(None) == 0

# Week 14
assert quicksort_by_minute(orders[::-1]) == orders
assert quicksort_depth(orders) == 9  # arrival order: one level per order
assert priciest_order(make_orders(8), 0, 7).order_id == 1003

# Week 15
index = OrderIndex()  # 8 buckets, so orders 1000 and 1008 collide
for order in orders:
    index.put(order)
assert index.get(1000) == orders[0] and index.get(1008) == orders[8]
assert index.get(-1) is None
assert has_duplicate_ids(orders + [orders[0]]) and not has_duplicate_ids(orders)
assert item_counts(make_orders(100))["veggie"] == 28
