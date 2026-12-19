import datetime

USERS = {
    "admin": "admin123",
    "cashier1": "shop2026"
}

def login():
    print("=" * 45)
    print("         STORE BILLING SYSTEM - LOGIN        ")
    print("=" * 45)
    
    attempts = 3
    while attempts > 0:
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        
        if username in USERS and USERS[username] == password:
            print(f"\nLogin successful! Welcome, {username}.\n")
            return username
        else:
            attempts -= 1
            print(f"Invalid credentials. Attempts left: {attempts}\n")
            
    print("Too many failed attempts. System locked.")
    return None

def collect_items():
    items = []
    while True:
        name = input("Enter item name (or 'done' to finish): ").strip()
        if name.lower() == 'done':
            break
        if not name:
            print("Item name cannot be empty.")
            continue

        try:
            qty = int(input(f"Quantity for {name}: "))
            price = float(input(f"Unit price for {name} (₹): "))
            if qty <= 0 or price < 0:
                print("Quantity must be > 0 and price cannot be negative.\n")
                continue
            items.append({
                "name": name,
                "qty": qty,
                "price": price,
                "total": qty * price
            })
            print("Item added!\n")
        except ValueError:
            print("Invalid input! Enter numbers only for quantity and price.\n")
    return items

def create_receipt(cashier, customer, items, discount_pct=0.0, tax_pct=5.0):
    subtotal = sum(item["total"] for item in items)
    discount_amt = subtotal * (discount_pct / 100)
    taxable_amt = subtotal - discount_amt
    tax_amt = taxable_amt * (tax_pct / 100)
    grand_total = taxable_amt + tax_amt
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "=" * 48,
        "               RETAIL STORE RECEIPT             ",
        "=" * 48,
        f"Date     : {now}",
        f"Cashier  : {cashier}",
        f"Customer : {customer}",
        "-" * 48,
        f"{'Item':<18} {'Qty':>5} {'Price':>10} {'Total':>11}",
        "-" * 48
    ]

    for item in items:
        lines.append(
            f"{item['name'][:17]:<18} {item['qty']:>5} {item['price']:>10.2f} {item['total']:>11.2f}"
        )

    lines.extend([
        "-" * 48,
        f"{'Subtotal:':<35} ₹{subtotal:>10.2f}",
        f"{f'Discount ({discount_pct:.0f}%):':<35} -₹{discount_amt:>9.2f}",
        f"{f'GST ({tax_pct:.0f}%):':<35} +₹{tax_amt:>9.2f}",
        "=" * 48,
        f"{'GRAND TOTAL:':<35} ₹{grand_total:>10.2f}",
        "=" * 48,
        "          Thank you for shopping with us!       ",
        "=" * 48
    ])
    return "\n".join(lines)

def main():
    logged_in_user = login()
    if not logged_in_user:
        return

    customer_name = input("Enter customer name: ").strip() or "Walk-in Customer"
    print("\n--- Add Items to Cart ---")
    items = collect_items()

    if not items:
        print("Cart is empty. Billing cancelled.")
        return

    try:
        discount = float(input("\nEnter discount % (press Enter for 0): ") or 0)
        discount = max(0.0, min(discount, 100.0))
    except ValueError:
        discount = 0.0

    receipt = create_receipt(logged_in_user, customer_name, items, discount_pct=discount)
    print("\n" + receipt)

    if input("\nSave receipt to file? (y/n): ").strip().lower() == 'y':
        filename = f"bill_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w", encoding="utf-8") as file:
            file.write(receipt)
        print(f"Saved as {filename}")

if __name__ == "__main__":
    main()
