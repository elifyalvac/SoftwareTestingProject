from bookstore.orders import Bookstore
import pytest

# Testing that the order has been successfully created, the stock has decreased, and the order status is PLACED
def test_place_order_successfully():
    shop = Bookstore({'A': 5})

    total = shop.place('O1', 'A', 2, 2000)

    assert total == 5000
    assert shop.stock['A'] == 3
    assert shop.orders['O1']['quantity'] == 2
    assert shop.orders['O1']['total'] == 5000
    assert shop.orders['O1']['status'] == 'PLACED'


# Order all books in stock
def test_order_exactly_available_stock():
    shop = Bookstore({'A': 5})

    total = shop.place('O2', 'A', 5, 1000)

    assert shop.stock['A'] == 0
    assert shop.orders['O2']['quantity'] == 5
    assert shop.orders['O2']['status'] == 'PLACED'


# Insufficient stock
def test_order_more_than_available_stock():
    shop = Bookstore({'A': 5})

    with pytest.raises(ValueError):
        shop.place('O3', 'A', 6, 1000)

    assert shop.stock['A'] == 5
    assert shop.orders == {}


# Invalid order quantity
def test_zero_quantity_is_rejected():
    shop = Bookstore({'A': 5})

    with pytest.raises(ValueError):
        shop.place('O4', 'A', 0, 1000)

    assert shop.stock['A'] == 5
    assert shop.orders == {}


def test_negative_quantity_is_rejected():
    shop = Bookstore({'A': 5})

    with pytest.raises(ValueError):
        shop.place('O5', 'A', -1, 1000)

    assert shop.stock['A'] == 5
    assert shop.orders == {}



# Test for zero unit price
def test_zero_unit_price_is_rejected():
    shop = Bookstore({'A': 5})

    with pytest.raises(ValueError):
        shop.place('O6', 'A', 1, 0)

    assert shop.stock['A'] == 5
    assert shop.orders == {}

# Test for negative unit price
def test_negative_unit_price_is_rejected():
    shop = Bookstore({'A': 5})

    with pytest.raises(ValueError):
        shop.place('O7', 'A', 1, -100)

    assert shop.stock['A'] == 5
    assert shop.orders == {}

# Out-of-stock SKU test
def test_unknown_sku_is_rejected():
    shop = Bookstore({'A': 5})

    with pytest.raises(ValueError):
        shop.place('O8', 'B', 1, 1000)

    assert shop.stock['A'] == 5
    assert shop.orders == {}

# If the same order number is used again, the test will be performed
def test_duplicate_order_id_is_rejected():
    shop = Bookstore({'A': 5})

    shop.place('O9', 'A', 1, 1000)

    with pytest.raises(ValueError):
        shop.place('O9', 'A', 1, 1000)

    assert shop.stock['A'] == 4
    assert len(shop.orders) == 1



# Order submission tests
def test_ship_placed_order():
    shop = Bookstore({'A': 5})
    shop.place('O10', 'A', 2, 1000)

    stock_before_shipping = shop.stock['A']

    shop.ship('O10')

    assert shop.orders['O10']['status'] == 'SHIPPED'
    assert shop.stock['A'] == stock_before_shipping


# Test for ensuring that an already-sent order cannot be sent again
def test_ship_already_shipped_order():
    shop = Bookstore({'A': 5})
    shop.place('O11', 'A', 2, 1000)
    shop.ship('O11')

    stock_before = shop.stock['A']

    with pytest.raises(ValueError):
        shop.ship('O11')

    assert shop.orders['O11']['status'] == 'SHIPPED'
    assert shop.stock['A'] == stock_before


# Test for ensuring stock is restored when an order is cancelled
def test_cancel_placed_order():
    shop = Bookstore({'A': 5})
    shop.place('O12', 'A', 2, 1000)

    shop.cancel('O12')

    assert shop.orders['O12']['status'] == 'CANCELLED'
    assert shop.stock['A'] == 5


# Test for ensuring an already cancelled order cannot be cancelled a second time
def test_cancel_already_cancelled_order():
    shop = Bookstore({'A': 5})
    shop.place('O13', 'A', 2, 1000)
    shop.cancel('O13')

    stock_after_first_cancel = shop.stock['A']

    with pytest.raises(ValueError):
        shop.cancel('O13')

    assert shop.orders['O13']['status'] == 'CANCELLED'
    assert shop.stock['A'] == stock_after_first_cancel


# Test for ensuring that a submitted order cannot be cancelled
def test_cancel_shipped_order():
    shop = Bookstore({'A': 5})
    shop.place('O14', 'A', 2, 1000)
    shop.ship('O14')

    stock_before = shop.stock['A']

    with pytest.raises(ValueError):
        shop.cancel('O14')

    assert shop.orders['O14']['status'] == 'SHIPPED'
    assert shop.stock['A'] == stock_before


# For the purpose of testing the submission process using a non-existent order number
def test_ship_unknown_order():
    shop = Bookstore({'A': 5})

    with pytest.raises(KeyError):
        shop.ship('UNKNOWN')

    assert shop.stock['A'] == 5
    assert shop.orders == {}


# Test for cancelling a non-existent order
def test_cancel_unknown_order():
    shop = Bookstore({'A': 5})

    with pytest.raises(KeyError):
        shop.cancel('UNKNOWN')

    assert shop.stock['A'] == 5
    assert shop.orders == {}