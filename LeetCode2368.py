from typing import List
class Solution:
    def countPairs(self, n: int, edges: List[List[int]]) -> int:
        adj = {}
        nodosRestantes = set(range(n))
        for num in range(n):
            adj[num] = []
        
        for u, v in edges: 
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()
        tamañoIsla = []
        contador = 0

        if not nodosRestantes:
            return 0
            
        stack = [next(iter(nodosRestantes))] 

        while stack or nodosRestantes:
            if stack == []:
                tamañoIsla.append(contador)
                contador = 0
                
                if nodosRestantes: 
                    nextElemento = next(iter(nodosRestantes)) 
                    stack.append(nextElemento)
            if stack:
                nodo = stack.pop()
                if nodo in visited:
                    continue
                    
                visited.add(nodo)
                nodosRestantes.discard(nodo) 
                contador = contador + 1
                
                for vecino in adj[nodo]:
                    if vecino not in visited:
                        stack.append(vecino)
            

        suma = 0
        hola = tamañoIsla 
        for i in range(len(tamañoIsla)):
                for j in range (i + 1, len(tamañoIsla)):
                    suma = suma + tamañoIsla[i] * tamañoIsla[j]

        
        return suma, hola




n = 7
edges = [[0, 2], [0, 5], [2, 4], [1, 6], [5, 4]]

# 2. Crea una instancia de la clase
sol = Solution()

# 3. Llama al método "countPairs" en esa instancia
#    y pásale tus variables
resultado,suma = sol.countPairs(n, edges)
print(resultado)