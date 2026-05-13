import heapq
import math

grid = [
    [0, 0, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 0, 0]
]

start=(0,0)
goal=(2,3)


def heuristic(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def get_neighbors(pos,grid):
    row,col=pos
    directions=[(0,1),(1,0),(0,-1),(-1,0),      #straight
                (1,1),(-1,-1),(1,-1),(-1,1)]    #diagonal
    neighbors=[]

    for dr,dc in directions:
        r,c=row+dr,col+dc
        if 0<=r<len(grid) and 0<=c<len(grid[0]):
            if grid[r][c]==0:
                cost=math.sqrt(2) if dr!=0 and dc!=0 else 1
                neighbors.append(((r,c),cost))
    return neighbors


def astar(grid,start,goal):
    open_list=[]
    heapq.heappush(open_list,(0,start))
    came_from={}
    g_score={start:0}

    while open_list:
        current_f,current=heapq.heappop(open_list)
        if current==goal:
            return reconstruct_path(came_from,current)
        
        for neighbor,move_cost in get_neighbors(current,grid):
            tentative_g=g_score[current]+move_cost

            if neighbor not in g_score or tentative_g<g_score[neighbor]:
                came_from[neighbor]=current
                g_score[neighbor]=tentative_g
                f_score=tentative_g+heuristic(neighbor,goal)
                heapq.heappush(open_list,(f_score,neighbor))
    return None

def reconstruct_path(came_from,current):
    path=[current]
    while current in came_from:
        current=came_from[current]
        path.append(current)
    path.reverse()
    return path

path=astar(grid,start,goal)
if path:
    print("Path found:")
    print(path)

    for r in range(len(grid)):
        row_display=""
        for c in range(len(grid[0])):
            if (r,c)==start:
                row_display +="S "
            elif (r,c)==goal:
                row_display+="G "
            elif (r,c) in path:
                row_display+="* "
            elif grid[r][c]==1:
                row_display+="X "
            else: 
                row_display+=". " 
        print(row_display)
else:
    print("No Path Found")
    