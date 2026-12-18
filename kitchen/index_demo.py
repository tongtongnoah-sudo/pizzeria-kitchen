"""Week 15: collisions, chaining, and why bucket count matters."""

from kitchen.order_index import OrderIndex
from kitchen.orders import make_orders


def main() -> None:
    orders = make_orders(1_000)
    index = OrderIndex(bucket_count=8)
    index.put(orders[0])  # order 1000
    index.put(orders[8])  # order 1008
    print("Bucket 0 holds:", [key for key, _ in index.buckets[0]])
    found = index.get(1000)
    print("get(1000) ->", found.order_id if found else None)

    for bucket_count in [8, 1_024]:
        big_index = OrderIndex(bucket_count)
        for order in orders:
            big_index.put(order)
        longest = big_index.longest_chain()
        print(f"{bucket_count:>5} buckets: longest chain = {longest}")


if __name__ == "__main__":
    main()
