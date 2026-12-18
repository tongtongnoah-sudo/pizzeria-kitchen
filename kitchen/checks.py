"""Week 15: hashing patterns for everyday kitchen questions."""

from kitchen.orders import Order


def has_duplicate_ids(orders: list[Order]) -> bool:
    """O(n): one pass, asking a set 'have I seen this id already?'"""
    seen: set[int] = set()
    for order in orders:
        if order.order_id in seen:
            return True
        seen.add(order.order_id)
    return False


def item_counts(orders: list[Order]) -> dict[str, int]:
    """O(n): one pass, adding 1 to the item's count each time it appears."""
    counts: dict[str, int] = {}
    # Try it: for each order, add 1 to counts[order.item].
    # Hint: counts.get(key, 0) returns 0 for a key that isn't there yet.
    for order in orders:
        counts[order.item] = counts.get(order.item, 0) + 1
    return counts
