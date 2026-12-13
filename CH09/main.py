"""
Lab: "Cheapest Route" -- Weighted Graphs and Dijkstra's Algorithm
"""

from collections import deque

INFINITY = float("inf")


def find_lowest_cost_node(costs, processed):
    """
    Greedy selection step: among all nodes NOT already in `processed`,
    return the node with the smallest current cost. Return None if there
    are no more unprocessed nodes with a finite cost.

    This is the step that makes Dijkstra's algorithm a GREEDY algorithm:
    at every round we commit to whichever unprocessed node currently looks
    cheapest, and we never revisit that decision.
    """
    lowest_cost = INFINITY
    lowest_cost_node = None

    for node, cost in costs.items():
        if node not in processed and cost < lowest_cost:
            lowest_cost = cost
            lowest_cost_node = node

    return lowest_cost_node


def dijkstra(graph, start, finish):
    """
    Run Dijkstra's algorithm on a weighted graph represented as a
    dict-of-dicts, e.g. graph["start"] = {"a": 6, "b": 2}.

    Returns a tuple (costs, parents):
      costs   -- dict mapping node -> cheapest known cost from `start`
      parents -- dict mapping node -> the node we reached it cheapest from
    """
    costs = {}
    parents = {}

    for node in graph:
        costs[node] = INFINITY
        parents[node] = None

    for neighbor, weight in graph[start].items():
        costs[neighbor] = weight
        parents[neighbor] = start

    processed = []
    node = find_lowest_cost_node(costs, processed)

    while node is not None:
        cost = costs[node]
        neighbors = graph[node]
        for neighbor, weight in neighbors.items():
            new_cost = cost + weight
            if new_cost < costs[neighbor]:
                costs[neighbor] = new_cost
                parents[neighbor] = node
        # `processed` is required because Dijkstra's algorithm is greedy:
        # once a node is processed we are declaring "this is the final,
        # cheapest way to reach it." Without this list, the same
        # already-finalized node could be picked again forever (its cost
        # never grows on its own), so the loop would never terminate and
        # we'd redo the same relaxations infinitely instead of making
        # progress toward unprocessed nodes.
        processed.append(node)
        node = find_lowest_cost_node(costs, processed)

    return costs, parents


def build_path(parents, start, finish):
    """
    Walk the parents table backwards from `finish` to `start`, then
    reverse the result so it reads start -> ... -> finish.
    """
    path = []
        
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path

# Book's warm-up graph: Start / A / B / Finish (dict-of-dicts)
book_graph = {}
book_graph["start"] = {"a": 6, "b": 2}
book_graph["a"] = {"finish": 1}
book_graph["b"] = {"a": 3, "finish": 5}
book_graph["finish"] = {}


def bfs_shortest_path(graph, start, finish):
    """
    Provided from Chapter 6: breadth-first search finds the path with the
    FEWEST EDGES (hops) on an unweighted graph (dict-of-lists). This
    function is already implemented for you -- study it, don't edit it.
    """
    queue = deque([start])
    visited = set([start])
    parents = {start: None}

    while queue:
        node = queue.popleft()
        if node == finish:
            break
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node
                queue.append(neighbor)

    path = []
    node = finish
    while node is not None:
        path.append(node)
        node = parents.get(node)
    path.reverse()
    return path


# Unweighted version (dict-of-lists) -- same map, ignoring travel time.
sf_unweighted = {
    "twin_peaks": ["a", "c"],
    "a": ["b"],
    "b": ["golden_gate"],
    "c": ["d"],
    "d": ["e"],
    "e": ["golden_gate"],
    "golden_gate": [],
}

# Weighted version (dict-of-dicts) -- edge weights are travel time.
# The 3-segment route (twin_peaks -> a -> b -> golden_gate) is SLOWER
# than the 4-segment route (twin_peaks -> c -> d -> e -> golden_gate).
sf_weighted = {
    "twin_peaks": {"a": 10, "c": 3},
    "a": {"b": 10},
    "b": {"golden_gate": 10},
    "c": {"d": 3},
    "d": {"e": 3},
    "e": {"golden_gate": 3},
    "golden_gate": {},
}


# Trade graph with a negative-weight edge (a -> b costs -10).
# The TRUE cheapest route start -> a -> b -> finish costs 2 + (-10) + 5 = -3,
# but Dijkstra's algorithm will mark "b" as processed too early (via the
# direct start -> b edge, cost 1) and never reconsider it once the cheaper
# path through "a" is discovered.
negative_graph = {
    "start": {"b": 1, "a": 2},
    "a": {"b": -10, "finish": 100},
    "b": {"finish": 5},
    "finish": {},
}


def main():
    print("=== Part 1: Book's Start/A/B/Finish graph ===")
    costs, parents = dijkstra(book_graph, "start", "finish")
    print("Costs: ", costs)
    print("Parents: ", parents)
    path = build_path(parents, "start", "finish")
    print("Path: ", path)

    print("\n=== Part 2: Twin Peaks -> Golden Gate Bridge ===")
    bfs_path = bfs_shortest_path(sf_unweighted, "twin_peaks", "golden_gate")
    print("BFS path (fewest hops):", bfs_path)
    print("BFS hop count:", len(bfs_path) - 1)

    sf_costs, sf_parents = dijkstra(sf_weighted, "twin_peaks", "golden_gate")
    dijkstra_path = build_path(sf_parents, "twin_peaks", "golden_gate")
    print("Dijkstra path (lowest cost):", dijkstra_path)
    print("Dijkstra total cost:", sf_costs.get("golden_gate"))

    # BFS defines the shortest path by going through the path with the smallest amount of edges for an unweighted graph.
    # Dijkstra defines the shortest path by going through the path with the smallest total weight for a weighted graph

    print("\n=== Part 3: Negative-weight edge breaks Dijkstra ===")
    neg_costs, neg_parents = dijkstra(negative_graph, "start", "finish")
    print("Costs: ", neg_costs)
    print("Parents: ", neg_parents)
    neg_path = build_path(neg_parents, "start", "finish")
    print("Path: ", neg_path)
        
    print("Reported cost to finish:", neg_costs["finish"])
    print("True cheapest cost (by hand): 2 + (-10) + 5 = -3")

    # Initial state
    # start = 0
    # a = infinity
    # b = infinity
    # finish = infinity

    # Process start (distance = 0)
    # start -> a (weight = 2): dist[a] = 0 + 2 = 2
    # start -> b (weight = 1): dist[b] = 0 + 1 = 1
    # Mark start as processed

    # Process start (distance = 1)
    # b -> finish (weight = 5): dist[finish] = 1 + 5 = 6
    # Mark b as processed (finalized with shortest distance = 1)
    # This node is marked too early because Dijkstra’s algorithm locks a node in its shortest distance since paths grow
    # longer with non-negative edge weights.
    # When a negative edge is introduced, a later path bypass a finalized node and finds a cheaper route.
    # Because Dijkstra never re-evaluates finalized nodes, it fails to fix these errors and requires the Bellman-Ford
    # algorithm.

    # Process start (distance = 2)
    # a -> b (weight = -10): dist[b] = 2 + (-10) = -8
    # b is already marked as processed
    # a -> finish (weight = 100): dist[finish] = min(6, 2 + 100) = 6
    # Mark a as processed (finalized with shortest distance = 2)

    # Pick finish (distance 6) and finish.


    # The cost on an edge comes from a mathematical function that compresses real-world constraints into a single number.
    # Since the routing algorithm only minimizes the sum of the numbers, you cannot alter the route's real world
    # behavior by changing the calculation for a single number without changing a single line.


if __name__ == "__main__":
    main()
