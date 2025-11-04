from collections import deque


class Solution: 
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        
        length = len(grid)
        
        if grid[0][0] == 1 or grid[length - 1][length - 1] == 1:
            return -1

        queue = deque([(0, 0, 1)])
        
        visited = set([(0, 0)]) 
        
        directions = [(0, 1),(0, -1),(1, 0),(-1, 0),(1, 1),(1, -1),(-1, 1),(-1, -1)]
        
        destino = (length - 1, length - 1)

        while queue:
            r, c, dist = queue.popleft() 

            if (r, c) == destino:
                return dist  

            for dr, dc in directions:
                nr, nc = r + dr, c + dc 


                if (0 <= nr < length and 
                    0 <= nc < length and 
                    grid[nr][nc] == 0 and 
                    (nr, nc) not in visited):
                    

                    visited.add((nr, nc))
                    queue.append((nr, nc, dist + 1))

        return -1