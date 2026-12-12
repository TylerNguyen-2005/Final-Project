# Lab Report — Chapter 4: Quicksort

## Test Results

```
Part 1: Divide & Conquer warm-ups
recursive_sum: 52
recursive_count: 12
recursive_max: 10
binary_search_recursive (target=8): 9
binary_search_recursive (target=99): -1

Part 2: Quicksort
first pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
middle pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Part 3: Benchmark
shape             strategy    result            
------------------------------------------------
unsorted          first       0.000993 s        
unsorted          random      0.001224 s        
sorted            first       RecursionError    
sorted            random      0.001087 s        
reverse sorted    first       RecursionError    
reverse sorted    random      0.001067 s        
```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   - Quicksort is similar to splitting a pile of papers by last name. First, you pick a random paper with someone's name on it. Using the first letter or letters of the last name in the paper, sort the remaining paper based on if their letter or letters goes before or after the chosen paper. Repeat this process until every paper is sorted. In quicksort, the chosen paper represents the pivot. Just like the example, quicksort chooses an element in an array to pivot, sorts the other elements based on if they come before or after the pivot, and repeats this step until it fully sorted.

2. **A random pivot usually avoids the worst case. Why does randomness help here?**
   - The reason why choosing a random pivot helps is because it makes quicksort faster. If an array is already sorted and goes in order, the pivot goes through each element and takes o(n) time; which takes a long time to complete and creates the worst case scenario. If an array chooses a random pivot, it would take o(n log n); which is much faster than a sorted pivot.

3. **Where does sorting show up in software you actually use?**
   - Sorting commonly shows up in emails by time, music playlist by the name of the artist, and online shopping by price. Sorting can also be hidden under the hood such as an instant search/autocomplete, rendering 3D graphics, or navigating the road.
