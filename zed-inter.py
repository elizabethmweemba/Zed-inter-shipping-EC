import json
import time

# ===============================
#   ZAMWORLD SHOP BACKEND SYSTEM
#   Made by: Eliza (Founder)
# ===============================

orders_file = "orders.json"

# Load old orders if file exists
try:
    with open(orders_file, "r") as f:
        orders = json.load(f)
except:
    orders = []

# ====== CONFIG ======
usd_to_zmw = 27.0  # 1 USD = 27 ZMW
service_fee = 8.0  # USD profit per order

# Customs & VAT (simple simulation)
customs_rates = {
    "Phones/Electronics": 0.20,  # 20%
    "Clothes/Shoes": 0.15,       # 15%
    "Hair/Beauty": 0.10,          # 10%
    "Home Appliances": 0.25,      # 25%
    "Mixed": 0.18                 # 18%
}
vat_rate = 0.16  # 16% VAT

# ====== FUNCTIONS ======
def convert_to_kwacha(amount_usd):
    return amount_usd * usd_to_zmw

def calculate_total(product_price, shipping_price, customs_rate):
    customs_fee = product_price * customs_rate
    vat = (product_price + customs_fee) * vat_rate
    total = product_price + shipping_price + service_fee + customs_fee + vat
    return total, customs_fee, vat

def create_order():
    print("\n===== CREATE NEW ORDER =====")
    customer_name = input("Customer Name: ")
    product_name = input("Product Name: ")
    product_price = float(input("Product Price (USD): "))
    shipping_price = float(input("Shipping Cost (USD): "))

    print("\nSelect Supplier Country/Item Type:")
    print("1. Phones/Electronics")
    print("2. Clothes/Shoes")
    print("3. Hair/Beauty")
    print("4. Home Appliances")
    print("5. Mixed")
    choice = input("Choice (1-5): ")

    types = {
        "1": "Phones/Electronics",
        "2": "Clothes/Shoes",
        "3": "Hair/Beauty",
        "4": "Home Appliances",
        "5": "Mixed"
    }

    item_type = types.get(choice, "Mixed")
    customs_rate = customs_rates[item_type]

    total_cost_usd, customs_fee, vat = calculate_total(product_price, shipping_price, customs_rate)
    total_cost_zmw = convert_to_kwacha(total_cost_usd)

    order = {
        "customer": customer_name,
        "product": product_name,
        "item_type": item_type,
        "product_price_usd": product_price,
        "shipping_price_usd": shipping_price,
        "service_fee_usd": service_fee,
        "customs_fee_usd": round(customs_fee,2),
        "vat_usd": round(vat,2),
        "total_cost_usd": round(total_cost_usd,2),
        "total_cost_zmw": round(total_cost_zmw,2),
        "timestamp": time.ctime()
    }

    orders.append(order)

    with open(orders_file, "w") as f:
        json.dump(orders, f, indent=4)

    print("\n✅ Order Created Successfully!")
    print(f"Total Price for Customer: ${round(total_cost_usd,2)} / ZMW {round(total_cost_zmw,2)}")
    print("============================\n")

def view_orders():
    print("\n===== ALL ORDERS =====")
    if len(orders) == 0:
        print("No orders found.")
        return

    for i, order in enumerate(orders, 1):
        print(f"\nOrder #{i}")
        for key, value in order.items():
            print(f"{key.capitalize()}: {value}")
    print("======================\n")

def main():
    while True:
        print("\n=== ZAMWORLD SHOP BACKEND ===")
        print("1. Create New Order")
        print("2. View All Orders")
        print("3. Exit")
        choice = input("Choose option: ")

        if choice == "1":
            create_order()
        elif choice == "2":
            view_orders()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice, try again.")

# ===== RUN PROGRAM =====
main()

