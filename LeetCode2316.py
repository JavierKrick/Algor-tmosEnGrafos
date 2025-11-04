from typing import List

class Solution:
    def countPairs(self, n: int, edges: List[List[int]]) -> int:
        

        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            

        visited = [False] * n
        tamañoIsla = []

        for i in range(n):
            if not visited[i]:
                contador = 0
                stack = [i]
                visited[i] = True  
                
                while stack:
                    nodo = stack.pop()
                    contador += 1 
                    
                    for vecino in adj[nodo]:
                        if not visited[vecino]:
                            visited[vecino] = True
                            stack.append(vecino)
                
                tamañoIsla.append(contador)
        
        suma = 0
        nodos_restantes = n
        for tamaño in tamañoIsla:
            nodos_restantes -= tamaño
            suma += tamaño * nodos_restantes
            
        return suma