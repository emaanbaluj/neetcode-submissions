from typing import List

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> List[List[int]]:

        INF = 2147483647
        ROWS, COLS = len(grid), len(grid[0])

        # Brute Force
        # Time Complexity = O(ROWS * COLS * 4**(ROWS*COLS))
        # Space Complexity = O(ROWS * COLS)

        

        # def traverse(row, col, visited, distance):
        #     # Out of bounds or wall
        #     if row < 0 or row >= ROWS or col < 0 or col >= COLS or grid[row][col] == -1:
        #         return []

        #     # Already visited
        #     if (row, col) in visited:
        #         return []

        #     # Found a gate
        #     if grid[row][col] == 0:
        #         return [distance]

        #     # Mark as visited
        #     visited.add((row, col))

        #     # Explore all four directions
        #     distances = []
        #     distances += traverse(row+1, col, visited, distance+1)
        #     distances += traverse(row-1, col, visited, distance+1)
        #     distances += traverse(row, col+1, visited, distance+1)
        #     distances += traverse(row, col-1, visited, distance+1)

        #     # Backtrack (so other searches can reuse this cell)
        #     visited.remove((row, col))

        #     return distances

        # for row in range(ROWS):
        #     for col in range(COLS):
        #         if grid[row][col] == INF:
        #             all_distances = traverse(row, col, set(), 0)
        #             if all_distances:
        #                 grid[row][col] = min(all_distances)
        #             else:
        #                 grid[row][col] = INF  # unreachable

        # Improved Solution (BFS)
        def bfs(row,col):
            queue = deque([(row,col,0)])
            visited = []
            while queue:

                r,c,steps = queue.popleft()
                
           
                if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == -1 or (r,c) in visited: 
                    continue
                if grid[r][c] == 0:
                    
                    return steps
                else:
                    
                    visited.append((r,c))
                    
                    for dr, dc in [(1,0), (0,1), (-1,0), (0,-1)]:
                        
                        queue.append((r+dr,c+dc,steps+1))
            return -1

        for row in range(ROWS):
            for col in range(COLS):
                grid[row][col] = bfs(row,col)

