# Lab Report — Chapter 7: Trees and Huffman Coding

*Complete both sections and commit this file with your code.*

## Test Results

```
Part 1: Directory traversal
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css

DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css

Part 2: DFS vs BFS shortest path counterexample
DFS found target: target (took the FAR path)
BFS found target: target (took the CLOSE path)

Part 3: Mini Huffman coding
Character frequencies:
{'h': 1, 'u': 3, 'f': 4, 'm': 2, 'a': 1, 'n': 3, ' ': 5, 'c': 2, 'o': 2, 'd': 2, 'i': 3, 'g': 1, 'b': 1, 'l': 1, 's': 3, 't': 1, 'r': 3, 'e': 5, 'q': 1}
Code table:
{'f': '000', 'c': '0010', 'l': '00110', 'b': '00111', ' ': '010', 'e': '011', 'u': '1000', 'r': '1001', 'n': '1010', 'i': '1011', 's': '1100', 'q': '11010', 'o': '11011', 'm': '11100', 'd': '11101', 'h': '111100', 'g': '111101', 'a': '111110', 't': '111111'}
Encoded bitstring:
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100
Decoded text:
huffman coding builds trees from frequencies
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count:
179
```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   - BFS is similar to searching a building floor by floor. BFS explores a graph layer by layer. In this example, you go through every single room in that floor thoroughly. As for DFS, it is similar to following a hallway to its end. DFS explores a single branch as deeply as possible before backtracking. In this example, you go straight to the end and ignore all other doors. Once you reached a dead end, you go back to the other doors and check.

2. **Why do frequent letters get shorter codes? Use your own code table.**
   - More frequent characters have shorter Huffman codes since the algorithm builds a binary tree where the common characters are in the top and less common characters are deeper in the tree; it also saves time and space. For example, the letter A will be more commonly used compared to the letter Q.

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**
   - Decoders are able to read a stream of bits with no separators and avoid ambiguity because they use variable-length codes that satisfy the prefix property. They also ensures that no valid code is a prefix of any other valid code.
