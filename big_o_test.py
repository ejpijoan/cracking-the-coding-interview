import pytest
from big_o import foo, print_pairs

@pytest.mark.parametrize("nums, sum, product", [
    ([1, 2, 3, 4], 10, 24),
    ([0, 1, 2, 3], 6, 0),
    ([-1, 1, 2, 3], 5, -6)
])
def test_foo(nums, sum, product):
    assert foo(nums) == f"{sum} , {product}"

def test_print_pairs():
    assert print_pairs([1, 2, 3]) == [[1, 1], [1, 2], [1, 3], [2, 1], [2, 2], [2, 3], [3, 1], [3, 2], [3, 3]]
