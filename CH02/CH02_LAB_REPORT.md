# Lab Report — Chapter 2: Selection Sort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your sorted lists and your ranked artist output.*

```
3
0
0
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']
```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**
   - For selection sort, it is like picking a group of players to create a team. Suppose that you and another player are picking four people to form a team out of eight people. You are chosen to pick your players first and the rest will go to the other player's team. For this game, you decide to choose the tallest people. To find the tallest, you observe everyone's height and pick the one who is the tallest out of everyone. Since you have already chosen the tallest person, you cannot pick them again for your next pick. The next option is to pick the second tallest person out of the group and repeat this step for the last two people to create your groups.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   - Selection sort does four time the amount of work compared to a normal list. This is because a normal selection sort takes o(n^2) times, and twice the amount would take o(2(n^2)) times; which would be o(4n^2) times. For example, if [5, 3, 6, 2, 10] was twice the size, it would take 9 passes.

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**
   - Based on the code, arrays are used more often because they provide random access. Random access occurs when an element is being accessed using its index in square brackets. Usage of random access within the code are arr[I] and arr[smallest_index].