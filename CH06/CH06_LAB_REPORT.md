# Lab Report — Chapter 6: Breadth-First Search

## Test Results

```
Does anyone in my network know manufacturing? True
Does anyone in my network know Python? True
Does anyone know astronomy? False
Hops to nearest manufacturing contact: 2
Hops to nearest python contact: 3
Hops to nonexistent skill: -1
Path to python contact: ['you', 'claire', 'thom', 'diego']
Path to manufacturing contact: ['you', 'bob', 'anuj']
Is proposed ordering valid?: True
Path to compute a topological ordering:  ['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']
```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - An example scenario for breadth-first search is if you are trying to find someone close to you who is a technician. First, you ask each of your friends to see if they are technicians. If none of your friends are technician, you ask their friends. You must keep searching until you either find a technician, or you run out of friends. For breadth-first search, your friend list represent queue. In the queue, it follows a rule where the first one in the list is the first one out. For this example, you search your first friend on the list and move to the next one. Once your friends have been searched but none of them are technicians, you can do this same process for your friend's friends.

2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**
   - Without a searched set, this would create an infinite loop. When person A meets person B, the algorithm does not check if person A has been visited and will return back.

3. **Where does this show up in real software?**
   - Breadth-first search can be found through network hops. When data is sent through the internet, it jumps from one router to another; this is known as a network hop. Using a network hop, it calculates the minimum number of hops to get to point A to point B.
