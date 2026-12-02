from typing import List, Set, Tuple

class Solution:
    def exist(self, grid: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(grid), len(grid[0])
        path: Set[Tuple[int,int]] = set()
        
        def dfs(row,col, index):

            # if we've matched all characters
            if index == len(word):
                return True

            # bounds / visited / mismatch checks
            if row < 0 or row >= ROWS or col < 0 or col >= COLS:
                return False
            if (row, col) in path or grid[row][col] != word[index]:
                return False

            
            else:
                path.add((row,col))

                found = (dfs(row+1,col,index+1) or dfs(row-1, col, index+1) or dfs(row,col-1,index+1) or dfs(row,col+1,index+1))

                path.remove((row,col))
            return found


        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == word[0]:
                    found = dfs(row,col,0)
                    if found:
                        return True
        return False



        