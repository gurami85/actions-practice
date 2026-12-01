from math_utils import calculate_compound_interest

def test_calculate_compound_interest():
    assert calculate_compound_interest(10000, 5.3, 10)['final_amount'] == 16760.37
