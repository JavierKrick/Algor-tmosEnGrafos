# Asumo que 'List' fue importado (from typing import List)
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        filas = len(grid)
        columnas = len(grid[0])
        
        direcciones = [
            (-1, 0),  
            (1, 0),   
            (0, -1),  
            (0, 1)    
        ]
        
        visited = set()  
        contador = 0

        for r in range(filas):
            for c in range(columnas):
                
                if grid[r][c] == '1' and (r, c) not in visited:
                    
                    contador += 1
                    
                    stack = [(r, c)]
                    
                    visited.add((r, c)) 

                    while stack:
                        nodo_r, nodo_c = stack.pop()

                        for dr, dc in direcciones:
                            vecino_r = nodo_r + dr
                            vecino_c = nodo_c + dc

                            if 0 <= vecino_r < filas and 0 <= vecino_c < columnas:
                                if grid[vecino_r][vecino_c] == '1':
                                    if (vecino_r, vecino_c) not in visited:

                                        visited.add((vecino_r, vecino_c))
                                        stack.append((vecino_r, vecino_c))
                    


        return contador