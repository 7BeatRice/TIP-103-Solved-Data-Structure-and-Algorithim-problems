"""There is a directed graph of n nodes where each node represents a
 location in a zombie infested city. Each node is labeled from 0 to n - 1. 
 The graph is represented by a 0-indexed 2D integer array city where city[i] is an
   integer array of nodes adjacent to node i, meaning there is a directed edge from node i 
   to each node in city[i].

A node is a terminal location if it has no outgoing edges. A node is a safe location if
 every possible path starting from that node leads to a terminal location (or another safe 
 location).

Return an array containing all the safe locations (nodes) of the graph. T
he answer should be sorted in ascending order.


UMPIRE:
Understand: 
   Input:
   city: a 2ed list where the ith index contains a list of intergers correponding 
   to all the elements the ith value points directly to
   Output: a list of interger where all paths from the node leads to  a terminal node

     

  
   Edge case: For some nodes some paths leads to a terminal node, but not all
   -> therefore must check all paths and not just one
   No terminal node   
 
  
Match: 
-For all nodes in output there exist a valid ordering for all paths where 
the last node is a terminal node -> topological sort
  
   
Plan:
    -have a reverse adjacency list where key is dest and value is source.
    this allows us to trace back the set of nodes from the terminal node to 
    nodes allong a path that leads to a terminal nodes
    - have an array of indegrees which stores the number of 
    edges leaving each element/node
    -  have a queue add all elements with an indegree of zero to the queue
    this allows all the terminal elements to first be incldes
    -have an output list
    -pop from queue and add it to output
    -for all neighbors of the poped nodes, decrement their indegree value by 1
    -if any of their indegrees end up as zero add them to queue
    by doing this, were tracing back, and only including elements that do not
    have other paths that do not lead to the terminal nodes. If they did their indegree 
    would be decremented, but won't ever reach 0, there fore they would neer be added to the queue
    -this avoids having to check every single possible paths    


Implementation: see below

Evaluation:
Time: O(V+E) for every vertices we explore all its edges
Space: O(V+E): multiple data structure store all the vertices and some also store their adjacent nodes 
"""
from collections import defaultdict, deque
def eventual_safe_locations(city):
    destToSource = defaultdict(set)
    indegree = [0 for i in range(len(city))]
    queue = deque()

    for i in range(len(city)):
        for node in city[i]:
            destToSource[node].add(i)
        indegree[i] = len(city[i])  
    queue = deque([i for i in range(len(indegree)) if indegree[i] == 0])
    output = []
    while queue:
        curr = queue.popleft()
        output.append(curr)
        for elem in destToSource[curr]:
            indegree[elem] -= 1
            if indegree[elem] == 0:
                queue.append(elem)
    output.sort()           
    return output                    
    


city_1 = [
    [1,2], # Location 0
    [2,3], # Location 1
    [5],   # Location 2
    [0],   # Location 3
    [5],   # Location 4
    [],    # Location 5
    []     # Location 6
    ]

city_2 = [
    [1,2,3,4], # Location 0
    [1,2],     # Location 1
    [3,4],     # Location 2
    [0,4],     # Location 3
    []         # Location 4
    ]

print(eventual_safe_locations(city_1))
print(eventual_safe_locations(city_2))
"""Example Output:

[2,4,5,6]
Example 1 Explanation: The given graph is shown above.
Nodes 5 and 6 are terminal locations as there are no outgoing edges from either of them.
Every path starting at locations 2, 4, 5, and 6 all lead to either location 5 or 6.

[4]
Example 2 Explanation:
Only location 4 is a terminal location, and every path starting at node 4 leads to node 4."""