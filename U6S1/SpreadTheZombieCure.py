"""In the aftermath of the zombie apocalypse, a cure has been developed to stop the infection, 
but it must be distributed across a network of survivor camps. The camps are connected by 
communication lines, and you need to determine how quickly the cure can reach all the camps. 
Each camp is represented as a node in the network, and each communication line is represented 
as a directed edge with a travel time.

You are given an integer n, representing the number of camps (nodes),
and a list of travel times times, where times[i] = (u, v, w) indicates that 
it takes w time for the cure to travel from camp u to camp v. You will send 
the cure from a starting camp k.

Return the minimum time it takes for all camps to receive the cure. 
If it is impossible for all
   camps to receive the cure, return -1.
   
   

UMPIRE:
Understand: 
   Input: 
   -number of camps, n
   -a list of triplest (u, v, w) which means the edge from u to v weights w 
    - and a starting node, k
   

   Output:an interger representing the smallest unit of time to reach all camps from k
   -if not possible return -1
 
  
Match: 
-weighted edge, minimizing edge, directed graph -> djikstra's algo 

   
Plan:
    -create a list  of n+1 elements all initilize to 1
    -list[0] to 0, since camps start from the value 1
    -create a visted set
    -transform list of tuples to adjacency list:
        -key is u and value is tuple of v and w

   -create queue and add (k, 0) meaning kth element has a weight of 0 to it
    -while queue    
    -deque element
    -add elem[0] to visited
    -set list[queue] to min(current, elem[1]) -> elem 1 is the weight
    -iterare through node adjacecnt to elem
        - if not visited 
        -add the weight of current element to the nodes weight and append the node (as a tuple of
        its camp number and newweight)

     -if visted < n: return -1
     -return max(list)

 



Implementation: see below

Evaluation:
Time: O(n^2) since w have to iterate through a 2d array that is dependent on n
where n is the length of gears 
Space: O(n^2): We store all the components in a dict with their values being a list of gears   
   
"""

from collections import defaultdict
from collections import deque
def spread_cure(n, times, k):
   
    weights = [float("inf")] * (n+1)
    weights[0] = 0
    visited = set()
    adj = defaultdict(list)
    queue = deque()

    for u, v, w in times:
        adj[u].append((v, w))

    queue.append((k, 0))
    while queue:
        curr = queue.popleft()
        visited.add(curr[0])
        weights[curr[0]] = min(curr[1], weights[curr[0]])

        for elem in adj.get(curr[0], []):
            if elem[0] not in visited:
                newWeight  = elem[1] + weights[curr[0]] 
                queue.append((elem[0], newWeight))
    if len(visited) < n:
        return -1
    return max(weights)




times_1 = [(2, 1, 1), (2, 3, 1), (3, 4, 1)]
times_2 = [(1, 2, 1), (2, 3, 2), (1, 3, 4)]
times_3 = [(1, 2, 1)]

print(spread_cure(4, times_1, 2))
print(spread_cure(3, times_2, 1))
print(spread_cure(2, times_3, 2))
"""Example Output:

2
Example 1 Explanation: Starting from camp 2, the cure travels to camp 1 in 1 unit 
of time, to camp 3 in 1 unit of time, and from camp 3 to camp 4 in 1 additional unit of time. 
The cure reaches all camps within 2 units of time.

3
Example 2 Explanation: Starting from camp 1, the cure can reach camp 2 in 1 unit 
of time and camp 3 via camp 2 in a total of 3 units of time (1+2). Therefore, the 
minimum time to reach all camps is 3 units.

-1
Example 3 Explanation: It is impossible for the cure to travel from camp 2 to camp 1 
since there is no direct or indirect communication line to connect the camps."""