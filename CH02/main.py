"""
Lab Exercise: Selection Sort
Course: Introduction to Algorithms
Reference: Grokking Algorithms, Chapter 2 -- Selection Sort
"""

def find_smallest(arr):
    # Assume the first element is the smallest to start
    smallest_value = arr[0]
    smallest_index = 0

    # Loop over the rest of the list, looking for a smaller value
    for i in range(1, len(arr)):
        if arr[i] < smallest_value:
            smallest_value = arr[i]
            smallest_index = i

    return smallest_index


def selection_sort(arr):
    # Make a copy so we do not mutate the caller's list
    arr_copy = arr[:]
    
    # This will hold the sorted elements
    result = []

    # Keep pulling out the smallest remaining element until none are left
    while arr_copy:
        smallest_index = find_smallest(arr_copy)
        smallest_value = arr_copy.pop(smallest_index)
        result.append(smallest_value)

    return result


def rank_artists(plays):
    """
    plays: a dict mapping artist name -> play count

    Return a list of artist names ordered from MOST played to
    LEAST played.
    """
    artist_counts = list(plays.items())
    remaining = artist_counts[:]
    result = []

    while remaining:
        largest_index = 0
        largest_count = remaining[0][1]

        for i in range(1, len(remaining)):
            if remaining[i][1] > largest_count:
                largest_count = remaining[i][1]
                largest_index = i
        
        largest_pair = remaining.pop(largest_index)
        result.append(largest_pair[0])

    return result


if __name__ == "__main__":
    # ---- Part 1 tests: find_smallest ----
    print(find_smallest([5, 3, 6, 2, 10]))
    print(find_smallest([1, 2, 3]))
    print(find_smallest([7]))

    # ---- Part 2 tests: selection_sort ----
    print(selection_sort([5, 3, 6, 2, 10]))
    print(selection_sort([]))
    print(selection_sort([4, 4, 1]))

    original = [9, 1, 5]
    selection_sort(original)
    print(original)

    # ---- Part 3 test: rank_artists ----
    plays = {
        "Radiohead": 156,
        "Kishore Kumar": 141,
        "The Black Keys": 35,
        "Neutral Milk Hotel": 94,
        "Beck": 88,
        "The Strokes": 61,
        "Wilco": 111,
    }
    print(rank_artists(plays))


# ---- Part 4: Analysis Questions ----
# 1. find_smallest takes O(n) time, and selection sort calls it n times.
#    What is the overall running time?
#    O(n^2)
#
# 2. On each pass, the copy shrinks: you check n elements, then n - 1,
#    then n - 2, and so on. On average you check about 1/2 * n elements
#    per pass. Why is the running time still written as O(n^2) rather
#    than O(1/2 * n^2)?
#    It measures how fast the runtime grows as the input size increases.
#
# 3. Your implementation uses pop, which removes an element from the
#    middle of a list. Based on the array operation costs from Chapter 2,
#    what is the cost of that removal, and does it change the big O
#    running time of the sort?
#    The cost of removing an element is O(n). It does not change the overall Big O running time.


def selection_sort_in_place(arr):
    """
    Sorts arr in place (modifies the original list) by repeatedly
    finding the smallest remaining element and swapping it into
    its correct position.
    """
    for i in range(len(arr)):
        smallest_index = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[smallest_index]:
                smallest_index = j
        arr[i], arr[smallest_index] = arr[smallest_index], arr[i]

    return arr

# Advantage of in-place sorting: it uses O(1) extra space (aside from a
# few index variables), since it never builds a second list.
