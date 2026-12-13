# Lab Report — Chapter 10: Greedy Algorithms

## Test Results

```
Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value
3000
Part 2: Brute-force knapsack choice
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Part 2: Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Stations chosen, in order
['kone', 'ktwo', 'kthree', 'kfive']
Part 3: Exact solver combinations to check for 5 stations
32
Part 3: Exact solver combinations to check for 20 stations
1048576
Part 3: Exact solver combinations to check for 100 stations
1267650600228229401496703205376

Reflection
Huffman coding is the greedy algorithm that was already written in an earlier lab. It is exactly optimal because all methods are mapped with individual symbols to unique prefix-free binary codes using whole bit lengths, and achieves the minimum possible average codeword length. 
```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   - Say you are filling up a schedule for your college semester, but there are multiple classes that are conflicting with each other. To ensure you have the most amount of classes, you must choose the class that ends the earliest. For example, if you have a class that starts at 9:30 AM and ends at 12:10 PM, you can choose a class that starts at 12:30 PM or 1:00 PM but not a class that starts at 11:00 AM or 12:00 PM. In greedy strategy, the algorithm pick the locally optimal solution.

2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**
   - Greedy algorithms usually succeed in scheduling because the problem possesses the greedy choice property, and the knapsack lacks this property due to rigid capacity constraints and discrete item sizes. In scheduling, picking the activity that finishes early leaves the maximum possible time for remaining tasks, while knapsack grabs the highest-value-per-pound item can block smaller, more profitable combinations from fitting.

3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**
   - Huffman coding is exactly optimal because it repeatedly merges the two lowest-frequency nodes. It is a greedy choice that is provably optimal among all prefix-free binary codes for a given set of symbol frequencies.
