class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        N = len(isConnected) 
        adj = {} 

        for i in range(N):
            adj[i] = []
            for j in range(N):
                if isConnected[i][j] == 1 and i != j:
                    adj[i].append(j)
        
        contador = 0
        visited = set()
        
        for i in range(N):
            if i in visited:
                continue
            stack = [i]
            visited.add(i)
            contador = contador+1
            while stack:
                nodo = stack.pop()
                for vecino in adj[nodo]:
                    if vecino not in visited:
                        stack.append(vecino)
                        visited.add(vecino)
        return contador
            





            

        