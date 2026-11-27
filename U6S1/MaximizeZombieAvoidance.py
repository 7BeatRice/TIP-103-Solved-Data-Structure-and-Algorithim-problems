"""In a post-apocalyptic world, you need to find the safest path through a series of zombie-infested
zones. The zones are connected by roads, but each passage has a probability of success for safely
making it through without encountering zombies. You must find the path that maximizes your chances
of survival when traveling from one safe zone to another.

You are given an undirected graph with n nodes where each node represents a safe zone and each 
edge represents a road between two zones and has a probability of success. The graph is 
represented by an edge list, where edges[i] = [a, b] means that there is an undirected
passage between zone a and zone b with a probability of success succ_prob[i].

Given two zones, start and end, find the path that maximizes the probability of survival when 
traveling from the start zone to the end zone and return that maximum probability. If there is
no safe path from start to end, return 0. Round your answer to the nearest hundredth.

UMPIRE:
Understand: 
   Input:
   n- number of nodes
   edges- list of list where inner list is undirected edge
   succ_prob- list of float where the ith element is the prop of sucess for corressponding
   element
   start - node we are starting on
   end - node we are ending on
     

  
   Edge case: The start and end node are disconnected
   constraint: round to 2 decimal place 

Match: 
-maximum path of survival -> dijstra algo
  
   
Plan:
    -create  adjacency list add both elements of edge as key and val include their prob
    - if start or end not in adjacent list return 0 
    -create a prob array of n elements and set all elements to -1
    -set source to 1
    -check 
    -create a max heap
    -  add (0, source) to max heap
    -pop from max heap
    -if popped element equal target return its prob rounded to 2 decimals
    -go throug all element adjacent to popped element
    - multiply the current prob and with the neighbor prop and set it as newprbp
    -if newprob is greater than prob[neighbor] set prob[neightbor] to newprob
    -if so also add to maxheap (-newProb, neighbor )
    
    -at end if we haven't retuend then theres no path from start to end
        therefore return 0 


Implementation: see below

Evaluation:
Time: O(V+E) for every vertices we explore all its edges through bfs
Space: O(V+E): store adjacency list for all vertices, all its edges were stored

"""
import heapq
from collections import defaultdict
def max_survival_probability(n, edges, succ_prob, start, end):
    adj = defaultdict(set)
    prob = [-1] * n
    prob[start] = 1
    for i, (a, b) in enumerate(edges):
        adj[a].add((b, succ_prob[i]))
        adj[b].add((a, succ_prob[i]))
    if start not in adj or end not in adj:
        return 0
    heap = [(1, start)]

    while heap:
        currProb, curr = heapq.heappop_max(heap)
        if curr == end:
            return round(currProb, 2)
        for neighbor, val in adj[curr]:
            newProb = val * currProb
            if newProb > prob[neighbor]:
                prob[neighbor] = newProb
                heapq.heappush_max(heap, (newProb, neighbor))

    return 0 







edges_1 = [[0, 1], [1, 2], [0, 2]]
succ_prob_1 = [0.5, 0.5, 0.2]

print(max_survival_probability(3, edges_1, succ_prob_1, 0, 2))


edges_2 = [[0, 1], [1, 2], [0, 2]]
succ_prob_2 = [0.5, 0.5, 0.3]

print(max_survival_probability(3, edges_2, succ_prob_2, 0, 2))




edges_3 = [[0, 1]]
succ_prob_3 = [0.5]

print(max_survival_probability(2, edges_3, succ_prob_3, 0, 1))

edges_4 = [[0, 1], [2, 3]]
succ_prob_4 = [0.5, 0.7]

print(max_survival_probability(2, edges_4, succ_prob_4, 0, 2 ))

edges_5 = [[0, 1], [2, 3]]
succ_prob_5 = [0.5, 0.7]

print(max_survival_probability(2, edges_4, succ_prob_4, 0, 21 ))