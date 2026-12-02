class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        direction = [(1,0),(0,1),(-1,0),(0,-1)]
        queue = deque()
        fresh = 0
        minute = 0

        

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    fresh+=1
                if grid[row][col] == 2:
                    queue.append((row,col))

        while fresh > 0 and queue:
            print("Queue:", queue)
            print("Grid:", grid)
            print("Fresh Before:", fresh)
            for i in range(len(queue)):
                r,c = queue.popleft()
                print("Popped:", r,c)
                for dr,dc in direction:
                    new_row, new_col = r + dr, c + dc
                    print(new_row,new_col)
                    if new_row >= 0 and new_row < ROWS and new_col >= 0 and new_col <COLS and grid[new_row][new_col] == 1:
                        print("Fresh fruit found at:",new_row,new_col)
                        grid[new_row][new_col] = 2
                        fresh-=1
                        print("Fresh After:", fresh)
                        queue.append((r+dr,c+dc))
            minute+=1

        return minute if fresh == 0 else -1
        
                
            



                



                
                    

                    
                
        