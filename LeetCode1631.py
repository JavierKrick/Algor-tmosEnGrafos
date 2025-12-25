import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        
        n_rows = len(heights)
        n_cols = len(heights[0])
        
        heap = [(0, 0, 0)]  
        
        min_efforts = {}
        
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while heap:

            esfuerzo, fila, col = heapq.heappop(heap)

            if (fila, col) in min_efforts and min_efforts[(fila, col)] <= esfuerzo:
                continue
            
            min_efforts[(fila, col)] = esfuerzo

            if (fila, col) == (n_rows - 1, n_cols - 1):
                return esfuerzo

            altura_vieja = heights[fila][col] 

            for dr, dc in directions: 
                fila_nueva = fila + dr
                col_nueva = col + dc
                

                if 0 <= fila_nueva < n_rows and 0 <= col_nueva < n_cols:
                    
                    altura_nueva = heights[fila_nueva][col_nueva] 

                    costo_nuevo = abs(altura_vieja - altura_nueva)
                    

                    esfuerzo_nuevo = max(esfuerzo, costo_nuevo)

                    if (fila_nueva, col_nueva) not in min_efforts or min_efforts[(fila_nueva, col_nueva)] > esfuerzo_nuevo:
                        heapq.heappush(heap, (esfuerzo_nuevo, fila_nueva, col_nueva))
            
        
        return 0 