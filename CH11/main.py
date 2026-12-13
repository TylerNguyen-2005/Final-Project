"""
Lab: "Write It Down Once" -- Dynamic Programming
"""

def naive_knapsack(items, capacity, index, counter):
    """
    Naive recursive 0/1 knapsack: at each item, either take it or don't,
    and return the best value achievable from items[index:] given the
    remaining capacity.
    """
    counter[0] += 1
        
    if index >= len(items) or capacity <= 0:
        return 0

    weight, value = items[index]
    without_item = naive_knapsack(items, capacity, index + 1, counter)

    if weight <= capacity:
        with_item = value + naive_knapsack(items, capacity - weight, index + 1, counter)
        return max(without_item, with_item)

    return without_item


def dp_knapsack(items, capacity):
    """
    Bottom-up dynamic programming knapsack.

    Build a grid with one row per item (plus a row 0 for "no items yet")
    and one column per capacity value from 0 to capacity.

    # grid[i][j] is the maximum total value achievable using a subset of the first i items without exceeding a total
    # weight capacity of j.
    """
    rows = len(items) + 1
    cols = capacity + 1
        
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(1, rows):
        weight, value = items[i - 1]
        for j in range(cols):
            without_item = grid[i - 1][j]
            if weight <= j:
                with_item = value + grid[i - 1][j - weight]
                grid[i][j] = max(without_item, with_item)
            else:
                grid[i][j] = without_item

    best_value = grid[rows - 1][cols - 1]
    return grid, best_value


def print_grid(grid):
    """
    Print the grid in a readable, row-by-row format so students can
    actually look at the values that were computed.
    """
    for row_index, row in enumerate(grid):
        print("row {}: {}".format(row_index, row))


def longest_common_substring(a, b):
    """
    Return the longest common SUBSTRING of a and b (letters must be
    consecutive in both strings).

    Build a grid where grid[i][j] is 0 on a mismatch between a[i-1] and
    b[j-1], and grid[i-1][j-1] + 1 on a match. Track the largest value
    seen anywhere in the grid and the substring that produced it.
    """
    rows = len(a) + 1
    cols = len(b) + 1
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    max_len = 0
    end_index = 0

    for i in range(1, rows):
        for j in range(1, cols):
            if a[i - 1] == b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
                if grid[i][j] > max_len:
                    max_len = grid[i][j]
                    end_index = i
            else:
                grid[i][j] = 0

    return a[end_index - max_len:end_index]


def longest_common_subsequence(a, b):
    """
    Return the longest common SUBSEQUENCE of a and b (letters do NOT need
    to be consecutive, just in the same relative order).

    Same grid shape as longest_common_substring, but a different rule:
    on a match, grid[i][j] = grid[i-1][j-1] + 1; on a mismatch,
    grid[i][j] = max(grid[i-1][j], grid[i][j-1]).
    """
    rows = len(a) + 1
    cols = len(b) + 1
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(1, rows):
        for j in range(1, cols):
            if a[i - 1] == b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
            else:
                grid[i][j] = max(grid[i - 1][j], grid[i][j - 1])

    i, j = rows - 1, cols - 1
    result = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            result.append(a[i - 1])
            i -= 1
            j -= 1
        elif grid[i - 1][j] >= grid[i][j - 1]:
            i -= 1
        else:
            j -= 1

    result.reverse()
    return "".join(result)


if __name__ == "__main__":
    # 20 hardcoded (weight, value) items. Naive recursion is capped at the
    # first 18 of these to stay inside the autograder's time budget.
    items = [
        (2, 3), (3, 4), (4, 5), (5, 6), (9, 10),
        (1, 1), (6, 7), (7, 8), (8, 9), (10, 11),
        (2, 2), (3, 3), (4, 4), (5, 5), (6, 6),
        (7, 7), (8, 8), (9, 9), (10, 10), (1, 2),
    ]
    capacity = 50

    print("Part 1: Measure the waste")

    # Run the naive recursion on growing subsets of items: 3, 10, 18.
    # (Not 20 -- 18 keeps 2**n calls around half a million, well inside
    # the 15-second test budget; 20+ would risk blowing it.)
    for n in [3, 10, 18]:
        subset = items[:n]
        counter = [0]
        naive_knapsack(subset, capacity, 0, counter)
        print(n)
        print(counter[0])

    print("\nThe growth pattern of the recursion call has a rate of O(2^n) because each item has two choices to include or exclude, which doubles the work for every single item added.")

    print("\nPart 2: Fill the grid instead")

    # Use the same 18-item slice for a fair naive-vs-DP comparison.
    comparison_items = items[:18]
    comparison_counter = [0]
    naive_knapsack(comparison_items, capacity, 0, comparison_counter)

    grid, best_value = dp_knapsack(comparison_items, capacity)
    print_grid(grid)
    print("Best value (DP, all 18 items):", best_value)

    num_cells = (len(comparison_items) + 1) * (capacity + 1)
    print("Naive call count (18 items):", comparison_counter[0])
    print("DP grid cells filled (18 items):", num_cells)

    print("\nPart 3: Point the same technique somewhere else")

    word_a = "hish"
    word_b = "fish"
    word_c = "vista"

    print("hish vs fish")
    substring_ab = longest_common_substring(word_a, word_b)
    subsequence_ab = longest_common_subsequence(word_a, word_b)
    print("longest common substring:", substring_ab)
    print("longest common subsequence:", subsequence_ab)

    print("\nhish vs vista")
    substring_ac = longest_common_substring(word_a, word_c)
    subsequence_ac = longest_common_subsequence(word_a, word_c)
    print("longest common substring:", substring_ac)
    print("longest common subsequence:", subsequence_ac)

    print("\nTheir results can disagree because a substring requires matching characters to appear next to each other without gaps, while a subsequence requires matching characters to stay in the same order.")

    # -----------------------------------------------------------------
    # Reflection
    #
    # 1. What has to be true about a problem for the grid/DP approach to
    #    work at all? (Hint: subproblems that don't depend on each other,
    #    so each cell can be computed once and reused.)
    # For a grid/DP approach to work, the problem needs an optimal substructure, overlapping subproblems, and a directed dependency order between cells.
    #
    # 2. Name a real tool you've used that is built on this same idea
    #    (e.g. spell-check suggestions, `git diff`, DNA sequence
    #    alignment). Why does it need a DP-style grid?
    # A real tool that uses a DP-style grid is a git diff. A git diff needs a DP grid because finding the fewest edits to change one file into another requires evaluating overlapping subproblems.
    # -----------------------------------------------------------------
