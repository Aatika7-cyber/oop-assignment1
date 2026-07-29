import re
class Product:
    _total_count = 0
    def __init__(self, name: str, sku: str, price: float, quantity: int):
        self.name = name
        self.sku = sku
        self.price = price
        self.quantity = quantity
        Product._total_count += 1
    @property
    def price(self) -> float:
        return self._price
    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Price must be a number (int or float).")
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = float(value)
    @property
    def quantity(self) -> int:
        return self._quantity
    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Quantity must be an integer.")
        if value < 0:
            raise ValueError("Quantity cannot be negative.")
        self._quantity = value
    @property
    def line_value(self) -> float:
        """Computed property: returns price * quantity."""
        return self.price * self.quantity
    @property
    def is_low_stock(self) -> bool:
        """Computed property: True if quantity is less than 5."""
        return self.quantity < 5
    @classmethod
    def count(cls) -> int:
        """Returns the total number of Product instances created."""
        return cls._total_count
    @classmethod
    def from_csv_line(cls, line: str):
        """Factory method to construct a Product from a CSV string."""
        parts = [p.strip() for p in line.split(",")]
        if len(parts) != 4:
            raise ValueError("CSV line must contain exactly 4 comma-separated fields.")
        name, sku, price_str, quantity_str = parts
        try:
            price = float(price_str)
        except ValueError:
            raise TypeError("Price in CSV must be a valid number.")
        try:
            quantity = int(quantity_str)
        except ValueError:
            raise TypeError("Quantity in CSV must be a valid integer.")
        return cls(name, sku, price, quantity)
    @staticmethod
    def is_valid_sku(sku: str) -> bool:
        """Validates SKU format: exactly 3 uppercase letters followed by 3 digits."""
        if not isinstance(sku, str):
            return False
        return bool(re.match(r"^[A-Z]{3}\d{3}$", sku))
    def __repr__(self) -> str:
        return f"Product('{self.name}', '{self.sku}', {self.price}, {self.quantity})"