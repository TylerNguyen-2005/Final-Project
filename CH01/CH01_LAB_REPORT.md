# Lab Report — Chapter 1: Binary Search

## Test Results

```
9
10
9
2
128
7
8
256
8
9
1024
10
11
2048
11
12
10
10
3
100
100
6
1000
1000
9
10000
10000
13
100000
100000
16
1000000
1000000
19
10
11
```

## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
   - Binary search can be compared to searching for a word in a dictionary. While you could go through the whole dictionary from beginning to end to find your word, it would be faster and more convenient to start from the middle of the book. Then, you check to see if your word is on the left side or the right side based on the letter of the word. Once you choose your side, keep searching through the middle until you find your word.

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   - Since binary search cuts half of the size in a list, half the numbers of a doubled list is exactly the same size as a normal list. For example, searching through 8 items takes 4 steps (8, 4, 2, 1). While searching through 16 items takes 8 steps (16, 8, 4, 2, 1).

3. **Where does binary search show up in real software?**
   - Binary search shows up when a specific data point needs to be found in a large data set. Examples that uses binary search include database indexing and autocomplete features.