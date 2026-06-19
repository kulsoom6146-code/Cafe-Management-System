from collections import deque

# FIFO
orders_queue = deque()

# LIFO
payment_stack = []

GST = 0.10
order_id = 1


# ---------------- MENU (LINKED LIST) ----------------
class Node:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.next = None


class Menu:
    def __init__(self):
        self.head = None

    def add(self, name, price):
        n = Node(name, price)
        if not self.head:
            self.head = n
            return
        t = self.head
        while t.next:
            t = t.next
        t.next = n

    def get(self):
        res = []
        t = self.head
        while t:
            res.append((t.name, t.price))
            t = t.next
        return res


menu = Menu()

items = [
    ("Burger", 350),
    ("Pizza", 900),
    ("Zinger Burger", 450),
    ("Pasta", 500),
    ("Fries", 250),
    ("Coffee", 200),
    ("Tea", 120),
    ("Cold Drink", 150),
    ("Brownie", 180),
    ("Club Sandwich", 600)
]

# ---------------- DEALS ----------------
deals = [
    ("🔥 Combo Deal - Burger + Fries + Drink", 650),
    ("🍕 Pizza Party Deal", 999),
    ("☕ Coffee Combo - Sandwich + Coffee", 699),
    ("🍝 Pasta Deal + Cold Drink", 750)
]

for i in items:
    menu.add(i[0], i[1])


# ---------------- FIFO ORDER ----------------
def add_order(item):
    global order_id
    name, price = item
    orders_queue.append({
        "id": order_id,
        "name": name,
        "price": price
    })
    order_id += 1


def get_orders():
    return list(orders_queue)


def clear_orders():
    orders_queue.clear()


# ---------------- BILL ----------------
def subtotal():
    return sum(i["price"] for i in orders_queue)


def gst():
    return subtotal() * GST


def final_total(discount):
    sub = subtotal()
    tax = gst()
    disc = (sub * discount) / 100
    return sub + tax - disc


# ---------------- LIFO PAYMENT ----------------
def add_payment(amount):
    payment_stack.append(amount)


def last_payments():
    return list(payment_stack)[-5:]  # last 5 payments