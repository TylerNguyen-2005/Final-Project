# Lab Report — Chapter 9: Dijkstra's Algorithm

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — the costs table, the parents table, the path, and the
negative-weight result.*

```
=== Part 1: Book's Start/A/B/Finish graph ===
Costs:  {'start': inf, 'a': 5, 'b': 2, 'finish': 6}
Parents:  {'start': None, 'a': 'b', 'b': 'start', 'finish': 'a'}
Path:  ['start', 'b', 'a', 'finish']

=== Part 2: Twin Peaks -> Golden Gate Bridge ===
BFS path (fewest hops): ['twin_peaks', 'a', 'b', 'golden_gate']
BFS hop count: 3
Dijkstra path (lowest cost): ['twin_peaks', 'c', 'd', 'e', 'golden_gate']
Dijkstra total cost: 12

=== Part 3: Negative-weight edge breaks Dijkstra ===
Costs:  {'start': inf, 'a': 2, 'b': -8, 'finish': 6}
Parents:  {'start': None, 'a': 'start', 'b': 'a', 'finish': 'b'}
Path:  ['start', 'a', 'b', 'finish']
Reported cost to finish: 6
True cheapest cost (by hand): 2 + (-10) + 5 = -3
```

## Reflection Questions

1. **Explain Dijkstra's algorithm to someone who has never programmed.**
   - Say you are planning a drive with traffic. You could go to the path with fewer intersections since it has the shortest distance, but it might take a long time with traffic. Instead of taking the path with fewer intersections, you drive the path with the shortest time. While there might be more intersections and longer distances, you are less likely to encounter any traffic interferences. Dijkstra works similarly to this example. The nodes acts as intersections, the edges are the road you drive on, and the weights represents travel time. While BFS finds the shortest by going through the path with less nodes, Dijkstra finds the shortest by going through the path with less weights.

2. **Why does the algorithm always pick the cheapest unprocessed node next, instead of going in order?**
   - The algorithm pick the cheapest unprocessed node next so that the shortest path to that node has been found. If the algorithm goes in order, it would make a mistake with the shortest path.

3. **Where does the "cost" on an edge come from in real routing software, and how does changing what you measure change the answer without changing the algorithm?**
    - In real routing software, the "cost" on an edge comes from a single number that represents how expensive it is to travel down a path. Since the algorithm looks at the final raw numbers, the route can be changed by changing the calculation of the cost while having the algorithm stays exactly the same.