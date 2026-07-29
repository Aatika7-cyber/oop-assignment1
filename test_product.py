import pytest
from product import Product
def test_product_valid_creation():
    p = Product("Apple", "APL001", 1.5, 10)
    assert p.name == "Apple"
    assert p.sku == "APL001"
    assert p.price == 1.5
    assert p.quantity == 10
    assert p.line_value == 15.0
def test_invalid_price_raises_error():
    with pytest.raises(ValueError):
        Product("Apple", "APL001", -1.5, 10)
    with pytest.raises(TypeError):
        Product("Apple", "APL001", "invalid_price", 10)
def test_invalid_quantity_raises_error():
    with pytest.raises(ValueError):
        Product("Apple", "APL001", 1.5, -5)
    with pytest.raises(TypeError):
        Product("Apple", "APL001", 1.5, 3.5)
def test_low_stock_property():
    low_item = Product("Tea", "TEA001", 2.0, 3)
    normal_item = Product("Coffee", "COF001", 5.0, 10)
    assert low_item.is_low_stock is True
    assert normal_item.is_low_stock is False
def test_sku_validation():
    assert Product.is_valid_sku("MLK001") is True
    assert Product.is_valid_sku("mlk001") is False
    assert Product.is_valid_sku("MLK01") is False
def test_from_csv_line_factory():
    p = Product.from_csv_line("Milk, MLK001, 1.25, 12")
    assert p.name == "Milk"
    assert p.sku == "MLK001"
    assert p.price == 1.25
    assert p.quantity == 12