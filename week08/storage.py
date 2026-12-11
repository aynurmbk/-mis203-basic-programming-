from pathlib import Path

from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    if not MENU_FILE.exists():
        return menu
    with open(MENU_FILE, "r", encoding="utf-8") as f:
        line_number = 0
        for raw in f:
            line_number += 1
            line = raw.strip()
            if line == "":
                continue
            parts = line.split("|")
            try:
                if len(parts) != 5:
                    raise ValueError
                code = parts[0].strip().upper()
                name = parts[1].strip()
                category = parts[2].strip()
                price = float(parts[3])
                stock = int(parts[4])
                if category not in CATEGORIES:
                    raise ValueError
            except ValueError:
                print(f"Skipped line {line_number}: {line}")
                continue
            menu[code] = MenuItem(code, name, category, price, stock)
    return menu


def save_menu(menu):
    DATA.mkdir(exist_ok=True)
    with open(MENU_FILE, "w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(exist_ok=True)
    with open(ORDERS_FILE, "a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    orders = []
    if not ORDERS_FILE.exists():
        return orders
    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if line == "":
                continue
            parts = line.split("|")
            order_id = int(parts[0])
            customer = parts[1]
            items = {}
            for pair in parts[2].split(","):
                code, quantity = pair.split(":")
                items[code] = int(quantity)
            total = float(parts[3])
            orders.append((order_id, customer, items, total))
    return orders


def write_report(lines):
    DATA.mkdir(exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
