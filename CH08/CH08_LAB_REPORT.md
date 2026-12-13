# Lab Report — Chapter 8: Balanced Trees

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — both tree heights, comparison counts, and the AVL result.*

```
=== PART 1: Basic BST operations ===
In order:  [20, 30, 40, 50, 70]
Height:  3
Found?:  True
Tree search comparisons for largest value:  3

=== PART 2: Same values, different insertion order ===
Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12

=== PART 3: AVL rotations fix the shape ===
AVL tree height after sorted insertion: 4
AVL in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]

=== REFLECTION ===
See comments above for the reflection table.
```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   - A binary search tree is similar to guessing a number from 1 to 100. To win as fast as possible, you choose 50. If it is higher, choose 75 and choose 25 if it is lower. In a binary search tree, each number guessed are represented as nodes that goes deeper into the tree. It starts at the root node and chooses left for numbers lower than the root node or right for numbers higher than the root node. This process will keep going until it reaches its target number. 

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**
   - A tree loses its structural advantage of O(log n) time and turns into a linear structure. In this example, tree_b is already sorted and the program will keep going through each node until it reaches the end; this is similar to going through a plain list.
   
3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**
   - A tree a good fit because they can hold multiple keys and children. Trees also O(log n) time to insert or delete.
