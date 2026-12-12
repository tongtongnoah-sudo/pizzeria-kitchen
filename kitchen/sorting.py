"""Putting the kitchen's orders in order."""

from kitchen.orders import Order, make_orders


def selection_sort_by_total(orders: list[Order]) -> tuple[list[Order], int]:
    """O(n^2). Returns (a new list sorted by total_cents, comparisons made)."""
    remaining = list(orders)
    result: list[Order] = []
    comparisons = 0
    while remaining:
        smallest = remaining[0]
        for i in range(1, len(remaining)):
            comparisons += 1
            if remaining[i].total_cents < smallest.total_cents:
                smallest = remaining[i]
        result.append(smallest)
        remaining.remove(smallest)
    return result, comparisons


def quicksort_by_minute(orders: list[Order]) -> list[Order]:
    """Average O(n log n). Worst case O(n^2) when the pivot splits badly."""
    # Base Case: 0 or 1 orders are already sorted.
    if len(orders) < 2:
        return orders
    pivot = orders[0]
    earlier = [order for order in orders[1:] if order.minute <= pivot.minute]
    later = [order for order in orders[1:] if order.minute > pivot.minute]
    # Watch out: [pivot] is a list; a bare Order can't be joined with +.
    return quicksort_by_minute(earlier) + [pivot] + quicksort_by_minute(later)


def quicksort_depth(orders: list[Order]) -> int:
    """How many levels deep quicksort_by_minute recurses on this list."""
    if len(orders) < 2:
        return 0
    pivot = orders[0]
    earlier = [order for order in orders[1:] if order.minute <= pivot.minute]
    later = [order for order in orders[1:] if order.minute > pivot.minute]
    return 1 + max(quicksort_depth(earlier), quicksort_depth(later))


def priciest_order(orders: list[Order], low: int, high: int) -> Order:
    """Divide and conquer over orders[low..high]. Needs low <= high."""
    # Base Case: a range of one order is its own champion.
    if low == high:
        return orders[low]
    middle = (low + high) // 2
    left_champion = priciest_order(orders, low, middle)
    right_champion = priciest_order(orders, middle + 1, high)
    if left_champion.total_cents > right_champion.total_cents:
        return left_champion
    else:
        return right_champion


def main() -> None:
    pizza_orders = make_orders(10)
    pizza_orders_final = selection_sort_by_total(pizza_orders)
    print(pizza_orders_final)


if __name__ == "__main__":
    main()
