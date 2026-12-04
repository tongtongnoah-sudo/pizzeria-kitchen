"""Week 13: the ticket rail, a linked list of orders waiting for the oven."""

from kitchen.orders import Order


class Ticket:
    """One ticket clipped to the rail. It points at the ticket behind it."""

    # Watch out: "Ticket | None" needs quotes; Ticket isn't fully defined yet.
    def __init__(self, order: Order, next: "Ticket | None" = None) -> None:
        self.order = order
        self.next = next


def build_rail(orders: list[Order]) -> Ticket | None:
    """Clip every order to the rail, first order at the front."""
    front: Ticket | None = None
    for order in reversed(orders):
        front = Ticket(order, front)
    return front


def rail_length(ticket: Ticket | None) -> int:
    """A rail is 1 ticket long plus the length of the rail behind it."""
    if not ticket:
        return 0
    if ticket is None:
        return 0
    else:
        return 1 + rail_length(ticket.next)


def rail_total(ticket: Ticket | None) -> int:
    """The sum of total_cents of all tickets on the rail."""
    if not ticket:
        return 0
    else:
        return ticket.order.total_cents + rail_total(ticket.next)


def print_rail_backwards(ticket: Ticket | None) -> None:
    """Print the ticket rail in reverse."""
    if not ticket:
        return
    print_rail_backwards(ticket.next)
    print(ticket.order.order_id)


def rail_length_loop(ticket: Ticket | None) -> int:
    """The same answer with a loop: no call stack, so no depth limit."""
    length = 0
    while ticket is not None:
        length += 1
        ticket = ticket.next
    return length
