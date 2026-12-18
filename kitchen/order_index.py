"""Week 15: a toy hash map from order_id to Order, using chaining."""

from kitchen.orders import Order

Chain = list[tuple[int, Order]]  # One bucket: (order_id, order) pairs.


class OrderIndex:
    """Each bucket holds a chain, so colliding orders can share a bucket."""

    def __init__(self, bucket_count: int = 8) -> None:
        # Watch out: [[]] * bucket_count would make every bucket the same list.
        self.buckets: list[Chain] = [[] for _ in range(bucket_count)]

    def bucket_for(self, order_id: int) -> int:
        return hash(order_id) % len(self.buckets)

    def put(self, order: Order) -> None:
        chain = self.buckets[self.bucket_for(order.order_id)]
        for i, (key, _) in enumerate(chain):
            if key == order.order_id:
                chain[i] = (order.order_id, order)  # Same id: replace it.
                return
        chain.append((order.order_id, order))  # New id: add to the chain.

    def get(self, order_id: int) -> Order | None:
        # Try it: find this id's chain, walk its (key, order) pairs,
        # and return the order whose key matches. Otherwise return None.
        chain = self.buckets[self.bucket_for(order_id)]
        for i, (key, order) in enumerate(chain):
            if key == order_id:
                return order
        return None

    def longest_chain(self) -> int:
        return max(len(chain) for chain in self.buckets)
