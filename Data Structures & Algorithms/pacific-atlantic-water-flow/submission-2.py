from typing import List

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        result = []
        print(rows - 1, cols - 1)

        # 4-neighborhood
        DIRS = ((1,0), (-1,0), (0,1), (0,-1))

        def dfs(row: int, col: int, prev: int) -> bool:
            nonlocal pacific, atlantic

            # 1) bounds FIRST
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return False

            val = heights[row][col]
            

            # 2) visited guard
            if val == float('inf'):
                return False

            # 3) flow rule (outward from cell: can only go to <= height)
            if val > prev:
                return False

            # 4) ocean edges (two IFs so corners can be both)
            if row == 0 or col == 0:
                
                pacific = True
            if row == rows - 1 or col == cols - 1:
                
                atlantic = True

            if pacific and atlantic:
                
                return True

            # 5) mark visited, explore neighbors with PREV = current val, restore
            heights[row][col] = float('inf')
            found = False
            for dr, dc in DIRS:
                nr, nc = row + dr, col + dc
                if dfs(nr, nc, val):   # pass ORIGINAL val, not heights[row][col]
                    found = True
                    break
            heights[row][col] = val
            return found

        for row in range(rows):
            for col in range(cols):
                pacific = False
                atlantic = False
                # Start with the current cell’s height, not -inf
                if dfs(row, col, heights[row][col]):
                    result.append([row, col])

        return result
