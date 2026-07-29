from inventory import Inventory
from product import Product
SAMPLE = [
    "Milk, MLK001,1.25,12",
    "Bread, BRD002,0.90,3",
    "Eggs, EGG003,2.40,30",
    "Coffee, COF004,7.50,2",
]
def main():
    inventory = Inventory.from_lines(SAMPLE)
    print("=" * 60)
    print(f"{'MINIMART INVENTORY REPORT':^60}")
    print("=" * 60)
    print(f"{'SKU':<8} | {'Name':<10} | {'Price':<8} | {'Qty':<5} | {'Line Value':<10}")
    print("-" * 60)
    for sku in SAMPLE:
        sku_code = sku.split(",")[1].strip()
        prod = inventory.find(sku_code)
        if prod:
            print(
                f"{prod.sku:<8} | {prod.name:<10} | ${prod.price:<7.2f} | {prod.quantity:<5} | ${prod.line_value:<9.2f}")
    print("-" * 60)
    print(f"Total Inventory Value: ${inventory.total_value():.2f}")
    print(f"Total Product Instances Created: {Product.count()}")
    print("=" * 60)
    print("\n[!] LOW STOCK ALERTS (Quantity < 5):")
    low_stock_found = False
    for sku in [s.split(",")[1].strip() for s in SAMPLE]:
        prod = inventory.find(sku)
        if prod and prod.is_low_stock:
            print(f" - {prod.name} (SKU: {prod.sku}) -> Only {prod.quantity} remaining!")
            low_stock_found = True
    if not low_stock_found:
        print(" All items have sufficient stock.")
    print("=" * 60)
if __name__ == "__main__":
    main()