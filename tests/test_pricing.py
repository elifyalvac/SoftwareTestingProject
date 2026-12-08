from bookstore.pricing import discount_rate, shipping_fee, order_total
import pytest

# First test: 15% discount for premium customers (BVA)
def test_premium_discount_at_threshold():
    assert discount_rate(10000, True, False) == 15


# Second test: Just below the border (BVA)
def test_premium_discount_below_threshold():
    assert discount_rate(9999, True, False) == 10


# Third test: Just above the limit (BVA)
def test_premium_discount_above_threshold():
    assert discount_rate(10001, True, False) == 15


# Coupon check for premium customers
def test_premium_discount_does_not_stack_with_coupon():
    assert discount_rate(12000, True, True) == 15


# Discounts for non-premium customers
def test_non_premium_with_coupon():
    assert discount_rate(5000, False, True) == 5

def test_non_premium_without_coupon():
    assert discount_rate(5000, False, False) == 0


# Negative and zero subtotal tests
def test_negative_subtotal_raises_value_error():
    with pytest.raises(ValueError):
        discount_rate(-1, False, False)

def test_zero_subtotal_is_valid():
    assert discount_rate(0, False, False) == 0



# We are testing shipping costs
def test_free_shipping_at_threshold():
    assert shipping_fee(15000, False, False) == 0

def test_premium_shipping_below_threshold():
    assert shipping_fee(14999, True, False) == 500

def test_express_shipping_for_non_premium():
    assert shipping_fee(5000, False, True) == 1500


# Shipping threshold values (BVA)
def test_free_shipping_below_threshold():
    assert shipping_fee(14999, False, False) == 1000

def test_free_shipping_above_threshold():
    assert shipping_fee(15001, False, False) == 0


# Test of a scenario where both premium and express features are present simultaneously
def test_premium_shipping_with_express():
    assert shipping_fee(5000, True, True) == 500



# Initial total calculation test
def test_order_total_with_coupon_and_standard_shipping():
    assert order_total(5000, False, True, False) == 5750

# Test for rounding down the discount amount
def test_discount_amount_rounds_down_to_whole_cents():
    assert order_total(101, False, True, False) == 1096

# Total calculation with free shipping
def test_order_total_with_free_shipping():
    assert order_total(15000, False, False, False) == 15000


# Negative value test
def test_negative_subtotal_in_shipping_raises_value_error():
    with pytest.raises(ValueError):
        shipping_fee(-1, False, False)



def test_premium_below_threshold_with_coupon():
    assert discount_rate(5000, True, True) == 10
