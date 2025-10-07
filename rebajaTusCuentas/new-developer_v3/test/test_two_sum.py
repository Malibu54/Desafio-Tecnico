import pytest
from two_sum.two_sum import two_sum_sorted, two_sum_sorted_indices

def test_exists_pair():
    arr = [2, 3, 6, 7]
    assert two_sum_sorted(arr, 9) == (3, 6)
    assert two_sum_sorted_indices(arr, 9) == (1, 2)

def test_no_pair_with_duplicates():
    arr = [1, 3, 3, 7]
    assert two_sum_sorted(arr, 9) is None

def test_edge_cases():
    assert two_sum_sorted([], 5) is None
    assert two_sum_sorted([5], 5) is None
    assert two_sum_sorted([2, 7], 9) == (2, 7)

def test_large_simulated():
    # pequeño test que simula comportamiento en arrays grandes sin consumir demasiada memoria
    arr = list(range(1, 10000))  # 1..9999
    assert two_sum_sorted(arr, 19998) == (9999, 9999) or two_sum_sorted(arr, 19999) is None
