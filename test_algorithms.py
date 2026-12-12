"""Simple tests. Run with:  python test_algorithms.py"""
from algorithms import SORTS, DATA_TYPES, make_data, run_sort, solve_n_queens


def test_sorts():
    cases = [[], [1], [3, 1, 2], [5, 5, 5], [9, 8, 7, 6], [1, 2, 3, 4]]
    for kind in DATA_TYPES:
        cases.append(make_data(kind, 30))
    for name in SORTS:
        for data in cases:
            result, _, _ = run_sort(name, data)
            assert result == sorted(data), f"{name} failed on {data}"


def test_queens():
    for n in (4, 5, 6, 7, 8):
        steps, _, solved = solve_n_queens(n)
        assert solved
        board = steps[-1][0]
        assert sum(map(sum, board)) == n
    assert not solve_n_queens(3)[2]  # 3 queens has no solution


if __name__ == "__main__":
    test_sorts()
    test_queens()
    print("All tests passed!")
