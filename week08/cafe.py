CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def can_sell(self, quantity):
        return quantity >= 1 and quantity <= self.stock

    def sell(self, quantity):
        if self.can_sell(quantity):
            self.stock = self.stock - quantity
            return True
        return False

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return f"{self.code}  {self.name:<14}{self.category:<8}{self.price:>7.2f} TRY   stock: {self.stock}"


class Order:
    def __init__(self, order_id, customer, lines=None):
        self.order_id = order_id
        self.customer = customer
        self.lines = lines if lines is not None else []

    def add(self, item, quantity):
        if item.sell(quantity):
            line_total = item.price * quantity
            self.lines.append((item.code, item.name, quantity, line_total))
            return True
        return False

    def subtotal(self):
        total = 0
        for line in self.lines:
            total = total + line[3]
        return total

    def discount(self):
        if self.subtotal() >= 300:
            return self.subtotal() * 0.10
        return 0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        parts = []
        for code, name, quantity, line_total in self.lines:
            parts.append(f"{code}:{quantity}")
        items_text = ",".join(parts)
        return f"{self.order_id}|{self.customer}|{items_text}|{self.total():.2f}"

    def receipt(self):
        text = f"--- Order {self.order_id}: {self.customer} ---\n"
        for code, name, quantity, line_total in self.lines:
            text += f"{quantity} x {name:<14}{line_total:>8.2f} TRY\n"
        text += f"Subtotal: {self.subtotal():.2f} TRY\n"
        text += f"Discount: {self.discount():.2f} TRY\n"
        text += f"Total: {self.total():.2f} TRY"
        return text
