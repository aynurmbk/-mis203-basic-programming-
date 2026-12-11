from cafe import MenuItem, Order
from storage import (
    load_menu,
    save_menu,
    append_order,
    load_orders,
    write_report,
)

LOW_STOCK_LIMIT = 5


def show_menu(menu):
    for item in menu.values():
        print(item)


def take_order(menu):
    customer = input("Customer name: ").strip()
    if customer == "":
        print("Customer name cannot be empty.")
        return

    order_id = len(load_orders()) + 1
    order = Order(order_id, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()

        if code == "DONE":
            break

        if code not in menu:
            print("Unknown code.")
            continue

        text = input("Quantity: ").strip()
        try:
            quantity = int(text)
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]
        if not item.can_sell(quantity):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        order.add(item, quantity)
        print(f"Added: {quantity} x {item.name}")

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()
    if len(orders) == 0:
        print("No orders yet.")
        return
    for order_id, customer, items, total in orders:
        count = sum(items.values())
        print(f"{order_id} | {customer} | {count} items | {total:.2f} TRY")


def make_report(menu):
    orders = load_orders()
    lines = []

    order_count = len(orders)
    revenue = 0
    sold = {}
    by_category = {}

    for order_id, customer, items, total in orders:
        revenue += total
        for code, quantity in items.items():
            sold[code] = sold.get(code, 0) + quantity
            if code in menu:
                category = menu[code].category
                by_category[category] = by_category.get(category, 0) + quantity

    lines.append(f"Orders: {order_count}")
    lines.append(f"Revenue: {revenue:.2f} TRY")
    if order_count > 0:
        lines.append(f"Average order: {revenue / order_count:.2f} TRY")
    else:
        lines.append("Average order: 0.00 TRY")

    if len(sold) > 0:
        best_code = max(sold, key=sold.get)
        best_name = menu[best_code].name if best_code in menu else best_code
        lines.append(f"Best seller: {best_name} ({sold[best_code]})")
    else:
        lines.append("Best seller: none")

    lines.append("Items sold by category:")
    for category in ("coffee", "tea", "food"):
        lines.append(f"  {category}: {by_category.get(category, 0)}")

    low = []
    for item in menu.values():
        if item.stock < LOW_STOCK_LIMIT:
            low.append(f"{item.name} ({item.stock})")
    if len(low) > 0:
        lines.append("Low stock: " + ", ".join(low))
    else:
        lines.append("Low stock: none")

    for line in lines:
        print(line)
    write_report(lines)
    print("Report saved to data/report.txt")


def main():
    menu = load_menu()
    if len(menu) == 0:
        print("data/menu.txt not found. Create it first.")
        return

    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = input("\nmenu / order / history / report / quit: ").strip().lower()

        if command == "menu":
            show_menu(menu)
        elif command == "order":
            take_order(menu)
        elif command == "history":
            show_history()
        elif command == "report":
            make_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
