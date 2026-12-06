
from calculator import calculate_discount

def test_premium_discount():
    assert calculate_discount(1000, "premium") == 300

def test_member_discount():
    assert calculate_discount(1000, "member") == 200

def test_regular_discount():
    assert calculate_discount(1000, "regular") == 100
