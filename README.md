# A* Pathfinding Algorithm (Grid-Based)

## Overview
This project is a Python implementation of the A* (A-star) pathfinding algorithm on a 2D grid. It finds the shortest path between a start and goal position while avoiding obstacles, using both actual movement cost and a heuristic function to guide the search efficiently.

## Features
- Grid-based pathfinding system
- Supports obstacles (blocked cells)
- Uses Manhattan distance heuristic
- Allows diagonal and straight movement
- Reconstructs optimal path from start to goal
- Simple console visualization of results

## Algorithm
The A* algorithm combines:
- **g(n):** cost from start to current node  
- **h(n):** estimated cost from current node to goal (heuristic)  
- **f(n) = g(n) + h(n):** total estimated cost  

This ensures the shortest and most efficient path is found.

## Grid Representation
- `0` → walkable cell  
- `1` → obstacle  

## How It Works
1. Start node is added to the open list
2. The node with the lowest f-score is selected
3. Neighbors are evaluated and updated
4. Process repeats until the goal is reached
5. Path is reconstructed using a parent mapping system

## Future Improvements
- Graphical UI for visualization
- Interactive grid editing
- Step-by-step animation of the search process

## Tech Stack
- Python
- heapq (priority queue)
- math (heuristic calculations)
