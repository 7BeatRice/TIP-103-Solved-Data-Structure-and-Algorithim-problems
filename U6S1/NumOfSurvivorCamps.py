"""There are a series of survival camps that have cropped up around the city 
 the zombie apocalypse started. Given an m x n 2D binary grid city which represents
   a map of 1s (a survival camp) and 0s (zombie controlled land), use Union Find to
    return the number of islands.

A survival camp is surrounded by zombie controlled land and is formed by connecting 
adjacent 1s horizontally or vertically. You may assume all four edges of the grid are 
all surrounded by zombie controlled land.


UMPIRE:
Understand: 
   Input:
   2d list where the value of grid[i][j] is either 0 or 1 integer
   -1s are survival camps while 0 are zombie invested 


   Output:an int representing the number of survival camps

   Edgecase: Empty grid -> return 0
 
  
Match: 
-counting the num of horizonatally and vertically adjacent 1s as one camp
-> connected componets 
  
   
Plan:
    -create a list of tuples representing the directions you can move
    up, down, left, right
    -have a visited set
    -iterate through elements in grid
    -have variable number of element,
    -if element == 1 and element is not in visited increment call bfs (dfs is more convinent
    , but I want to practice bfs)
    -return number of elements
   




Implementation: see below

Evaluation:
Time: O(n*m) where m represents the len of grid[0] and n represent len of grid
Space: O(n*m): worst case all the elements are 1 so they are all stored in queue and visted


"""
from collections import deque
def num_camps(city):
    visited = set()
    output = 0
    directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

    def bfs(i, j):
        queue = deque()
        queue.append((i, j))
        while queue:
            x, y =  queue.popleft()
            visited.add((x, y))
            for dx, dy in directions:
                newx, newy = x+dx, y+dy
                if (0 <= newx < len(city) and 0<= newy < len(city[0]) and 
                city[newx][newy] == 1 and (newx, newy) not in visited):
                    queue.append((newx, newy))  
    for i in range(len(city)):
        for j in range(len(city[0])):
            if city[i][j] == 1 and (i, j) not in visited:
                output+=1
                bfs(i, j)
    return output             

city_1 = [
  [1,1,1,1,0],
  [1,1,0,1,0],
  [1,1,0,0,0],
  [0,0,0,0,0]
]

city_2 = [
  [1,1,0,0,0],
  [1,1,0,0,0],
  [0,0,1,0,0],
  [0,0,0,1,1]
]
city_3 = [[]]
city_4 = [[1]]

print(num_camps(city_1))
print(num_camps(city_2))
print(num_camps(city_3))
print(num_camps(city_4))
"""Example Output:

1
3"""