class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)

        for u,v,w in times:
            adj[u].append((v,w))
        
        distancias = {}

        pq = [(0,k)]

        visited = set()

        while pq:
            costoActual, nodo = heapq.heappop(pq)
            if nodo in visited:
                continue
            
            distancias[nodo] = costoActual

            visited.add(nodo)

            for (vecino, costo) in adj[nodo]:
                if vecino not in visited:
                    costoNuevo = costoActual + costo
                    heapq.heappush(pq,(costoNuevo,vecino))
        
        if len(visited) < n:
            return -1
        
        return max(distancias.values())
