from typing import Dict, List, Optional
from product import Product
class Inventory:
    def __init__(self):
        self._products: Dict[str, Product] = {}
    def add(self, product: Product) -> None:
        """Adds a Product instance to the inventory."""
        if not isinstance(product, Product):
            raise TypeError("Only Product instances can be added to the inventory.")
        if not Product.is_valid_sku(product.sku):
            raise ValueError(f"Invalid SKU format: {product.sku}")
        self._products[product.sku] = product
    def remove(self, sku: str) -> Optional[Product]:
        """Removes and returns a product by SKU."""
        return self._products.pop(sku, None)
    def find(self, sku: str) -> Optional[Product]:
        """Finds and returns a product by SKU."""
        return self._products.get(sku)
    def total_value(self) -> float:
        """Calculates the total value of all products in inventory."""
        return sum(p.line_value for p in self._products.values())
    @classmethod
    def from_lines(cls, lines: List[str]):
        """Factory method to create an Inventory instance from a list of CSV strings."""
        inventory = cls()
        for line in lines:
            if line.strip():
                product = Product.from_csv_line(line)
                inventory.add(product)
        return inventory