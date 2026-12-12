"""
Lab: Six Degrees -- Graph Modeling & Breadth-First Search
Chapter 6 concepts: representing a network as a graph (dict of lists),
and using a queue-based BFS to answer "is there a path?" and
"what's the shortest path?", plus a topological sort mini-exercise.
"""

import collections

# ---------------------------------------------------------------------------
# PART 1 DATA: a small professional/social network
# graph["you"] = ["alice", "bob", "claire"]  <-- book's exact pattern
# NOTE: this graph deliberately contains a CYCLE (peggy -> you) so that
# your search() function MUST use a `searched` set or it will hang forever!
# ---------------------------------------------------------------------------
network = {
    "you": ["alice", "bob", "claire"],
    "alice": ["peggy"],
    "bob": ["anuj", "peggy"],
    "claire": ["thom", "jonny"],
    "peggy": ["you", "maria"],   # cycle back to "you"!
    "anuj": [],
    "thom": ["diego"],
    "jonny": ["sam"],
    "maria": ["lee"],
    "diego": [],
    "sam": [],
    "lee": [],
}

# Which skill(s) each person has. Used by person_has_skill().
skills = {
    "you": ["project_management"],
    "alice": ["design"],
    "bob": ["sales"],
    "claire": ["marketing"],
    "peggy": ["finance"],
    "anuj": ["manufacturing"],
    "thom": ["design"],
    "jonny": ["sales"],
    "maria": ["manufacturing"],
    "diego": ["python"],
    "sam": ["python"],
    "lee": ["manufacturing"],
}


def person_has_skill(name, skill_to_find):
    """
    Return True if `name` has `skill_to_find` in the skills dict, else False.
    This is the book's `person_is_seller` analog.
    """
    persons_skills = skills.get(name, [])
    return skill_to_find in persons_skills


def search(start_name, skill_to_find):
    """
    Breadth-first search over `network` starting at start_name.
    Return True if some person reachable from start_name has skill_to_find,
    otherwise return False.
    """
    search_queue = collections.deque()
    search_queue.extend(network[start_name])
    searched = set()
    
    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                return True
            else:
                search_queue.extend(network[person])
                searched.add(person)
    
    return False


def search_shortest_path(start_name, skill_to_find):
    """
    Same idea as search(), but return the SHORTEST number of hops (int)
    from start_name to the first person with skill_to_find.
    Return -1 if no one in the network has the skill.
    """
    
    search_queue = collections.deque([(neighbor, 1) for neighbor in network[start_name]])
    searched = set()
    
    while search_queue:
        person, distance = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                return distance
            else:
                for neighbor in network[person]:
                    search_queue.append((neighbor, distance + 1))
                searched.add(person)
    
    return -1


def search_with_path(start_name, skill_to_find):
    """
    Same as search_shortest_path, but also reconstruct and
    return the actual path as a list of names, e.g. ["you", "bob", "anuj"].
    Return an empty list [] if no one is found.
    """
    search_queue = collections.deque(network[start_name])
    searched = set()
    came_from = {neighbor: start_name for neighbor in network[start_name]}
    
    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                # walk backwards through came_from to build the path
                path = [person]
                while path[-1] != start_name:
                    path.append(came_from[path[-1]])
                path.reverse()
                return path
            else:
                for neighbor in network[person]:
                    if neighbor not in came_from:
                        came_from[neighbor] = person
                        search_queue.append(neighbor)
                searched.add(person)
    
    return []

# dependency_graph[step] = [steps that must happen BEFORE `step`]
dependency_graph = {
    "create_repo_template": [],
    "write_starter_code": ["create_repo_template"],
    "write_tests": ["write_starter_code"],
    "create_classroom_assignment": ["write_starter_code", "write_tests"],
    "invite_students": ["create_classroom_assignment"],
    "grade_submissions": ["invite_students"],
}

# A proposed ordering to check for validity
proposed_order = [
    "create_repo_template",
    "write_starter_code",
    "write_tests",
    "create_classroom_assignment",
    "invite_students",
    "grade_submissions",
]


def is_valid_order(order, dep_graph):
    """
    Return True if `order` is a valid topological ordering of dep_graph,
    i.e. every step appears only after all of its dependencies.
    """
    position = {step: idx for idx, step in enumerate(order)}
    
    for step, dependencies in dep_graph.items():
        if step not in position:
            return False
        for dep in dependencies:
            if dep not in position or position[dep] >= position[step]:
                return False

    return True


def topological_sort(dep_graph):
    """
    Return a valid topological ordering (list of step names) of dep_graph.
    A simple, non-optimal approach is fine: repeatedly find a step whose
    dependencies have all already been placed in the result list, add it,
    and repeat until every step has been placed.
    """
    order = []
    
    while len(order) < len(dep_graph):
        for step, dependencies in dep_graph.items():
            if step not in order and all(dep in order for dep in dependencies):
                order.append(step)
                break  
 
    return order


if __name__ == "__main__":
    found_manufacturing = search("you", "manufacturing")
    print("Does anyone in my network know manufacturing?", found_manufacturing)

    found_python = search("you", "python")
    print("Does anyone in my network know Python?", found_python)                     

    print("Does anyone know astronomy?", search("you", "astronomy"))

    distance_manufacturing = search_shortest_path("you", "manufacturing")
    print("Hops to nearest manufacturing contact:", distance_manufacturing)
  
    print("Hops to nearest python contact:", search_shortest_path("you", "python"))

    print("Hops to nonexistent skill:", search_shortest_path("you", "astronomy"))

    path_to_python = search_with_path("you", "python")
    print("Path to python contact:", path_to_python)

    print("Path to manufacturing contact:", search_with_path("you", "manufacturing"))
  
    order_is_valid = is_valid_order(proposed_order, dependency_graph)
    print("Is proposed ordering valid?:", order_is_valid)

    computed_order = topological_sort(dependency_graph)
    print("Path to compute a topological ordering: ", computed_order)
