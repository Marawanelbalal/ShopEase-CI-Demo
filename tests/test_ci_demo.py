def calculate_total(price, discount):
    return price - discount


def test_calculate_total():
    result = calculate_total(100, 20)

    assert result == 80