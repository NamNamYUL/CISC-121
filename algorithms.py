"""Sorting & Queens Lab - core algorithms (no GUI code).

Every algorithm can record "frames" (snapshots of its progress) into a list
called `steps`, so the interface can replay it one step at a time.
Counters are kept in a dictionary called `stats`.
"""
import random

COMPLEXITY = {
    "Bubble Sort": "O(n²)",
    "Selection Sort": "O(n²)",
    "Insertion Sort": "O(n²)",
    "Merge Sort": "O(n log n)",
    "Quick Sort": "O(n log n) average, O(n²) worst",
}


# ---------------------------------------------------------------- helpers
def snapshot(steps, arr, marks, message):
    """Record one frame (copy of the list, highlighted indexes, message)."""
    if steps is not None:
        steps.append((arr[:], marks, message))


def make_data(kind, n):
    """Create a test list of n numbers of the requested kind."""
    if kind == "Reversed":
        return [100 - i * 90 // n for i in range(n)]
    data = [random.randint(5, 100) for _ in range(n)]
    if kind == "Nearly sorted":
        data.sort()
        for _ in range(max(1, n // 10)):
            i, j = random.randint(0, n - 1), random.randint(0, n - 1)
            data[i], data[j] = data[j], data[i]
    elif kind == "Few unique values":
        choices = [10, 40, 70, 95]
        data = [random.choice(choices) for _ in range(n)]
    return data


DATA_TYPES = ["Random", "Nearly sorted", "Reversed", "Few unique values"]


# ------------------------------------------------------- quadratic sorts
def bubble_sort(arr, stats, steps=None):
    """Repeatedly swap neighbours that are out of order."""
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            stats["comparisons"] += 1
            snapshot(steps, arr, [j, j + 1], f"Compare {arr[j]} and {arr[j + 1]}")
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                stats["moves"] += 1
                snapshot(steps, arr, [j, j + 1], "Swap!")
                swapped = True
        if not swapped:  # already sorted: stop early
            break


def selection_sort(arr, stats, steps=None):
    """Find the smallest remaining item and put it in place."""
    n = len(arr)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            stats["comparisons"] += 1
            snapshot(steps, arr, [smallest, j], f"Looking for the smallest: {arr[j]} vs {arr[smallest]}")
            if arr[j] < arr[smallest]:
                smallest = j
        if smallest != i:
            arr[i], arr[smallest] = arr[smallest], arr[i]
            stats["moves"] += 1
            snapshot(steps, arr, [i, smallest], f"Swap smallest ({arr[i]}) into position {i}")


def insertion_sort(arr, stats, steps=None):
    """Slide each item left until it sits in the right place."""
    for i in range(1, len(arr)):
        j = i
        while j > 0:
            stats["comparisons"] += 1
            snapshot(steps, arr, [j - 1, j], f"Compare {arr[j - 1]} and {arr[j]}")
            if arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                stats["moves"] += 1
                snapshot(steps, arr, [j - 1, j], "Slide left")
                j -= 1
            else:
                break


# ------------------------------------------------------ recursive sorts
def merge_sort(arr, stats, steps=None, lo=0, hi=None):
    """Split in half (recursion), sort each half, then merge them."""
    if hi is None:
        hi = len(arr) - 1
    if lo >= hi:  # base case: 0 or 1 item
        return
    mid = (lo + hi) // 2
    merge_sort(arr, stats, steps, lo, mid)
    merge_sort(arr, stats, steps, mid + 1, hi)

    left, right = arr[lo:mid + 1], arr[mid + 1:hi + 1]
    i = j = 0
    k = lo
    while i < len(left) and j < len(right):
        stats["comparisons"] += 1
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        stats["moves"] += 1
        snapshot(steps, arr, [k], f"Merging [{lo}..{hi}]: write {arr[k]}")
        k += 1
    for rest in (left[i:], right[j:]):  # copy whatever is left over
        for value in rest:
            arr[k] = value
            stats["moves"] += 1
            snapshot(steps, arr, [k], f"Merging [{lo}..{hi}]: write {value}")
            k += 1


def quick_sort(arr, stats, steps=None, lo=0, hi=None):
    """Pick a pivot, put smaller items before it, then recurse on each side."""
    if hi is None:
        hi = len(arr) - 1
    if lo >= hi:
        return
    pivot = arr[hi]
    boundary = lo
    for j in range(lo, hi):
        stats["comparisons"] += 1
        snapshot(steps, arr, [j, hi], f"Compare {arr[j]} with pivot {pivot}")
        if arr[j] < pivot:
            arr[boundary], arr[j] = arr[j], arr[boundary]
            stats["moves"] += 1
            snapshot(steps, arr, [boundary, j], f"{arr[boundary]} is smaller than the pivot: move it left")
            boundary += 1
    arr[boundary], arr[hi] = arr[hi], arr[boundary]
    stats["moves"] += 1
    snapshot(steps, arr, [boundary], f"Pivot {pivot} placed at index {boundary}")
    quick_sort(arr, stats, steps, lo, boundary - 1)
    quick_sort(arr, stats, steps, boundary + 1, hi)


SORTS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
}


def run_sort(name, data, record=True):
    """Sort a copy of data. Returns (sorted list, stats, frames or None)."""
    arr = data[:]
    stats = {"comparisons": 0, "moves": 0}
    steps = [] if record else None
    snapshot(steps, arr, [], "Start")
    SORTS[name](arr, stats, steps)
    snapshot(steps, arr, [], "Sorted!")
    return arr, stats, steps


# ---------------------------------------------------------------- N-Queens
def is_safe(board, row, col):
    """Can a queen go at (row, col)? Only rows above can contain queens."""
    for r in range(row):
        if board[r][col] == 1:
            return False
    r, c = row - 1, col - 1
    while r >= 0 and c >= 0:  # upper-left diagonal
        if board[r][c] == 1:
            return False
        r, c = r - 1, c - 1
    r, c = row - 1, col + 1
    while r >= 0 and c < len(board):  # upper-right diagonal
        if board[r][c] == 1:
            return False
        r, c = r - 1, c + 1
    return True


def place_queens(board, row, steps, stats):
    """Backtracking: try each column in this row, recurse, undo if stuck."""
    n = len(board)
    if row == n:
        return True
    for col in range(n):
        stats["tried"] += 1
        if is_safe(board, row, col):
            board[row][col] = 1
            steps.append(([line[:] for line in board], f"Place queen at row {row}, column {col}"))
            if place_queens(board, row + 1, steps, stats):
                return True
            board[row][col] = 0  # backtrack
            stats["backtracks"] += 1
            steps.append(([line[:] for line in board], f"Dead end! Backtrack: remove queen from row {row}, column {col}"))
    return False


def solve_n_queens(n):
    """Returns (frames, stats, solved)."""
    board = [[0] * n for _ in range(n)]
    steps = [([line[:] for line in board], "Empty board")]
    stats = {"tried": 0, "backtracks": 0}
    solved = place_queens(board, 0, steps, stats)
    return steps, stats, solved
