

def restricciones(n, edges, restricted):
    restricted = set(restricted)
    adj = {}
    for num in range(n):
        adj[num] = []
    for i in edges:
        if i[0] not in restricted and i[1] not in resricted:
            adj[i[0]].append(adj[i[1]])
            adj[i[1]].append(adj[i[0]])
    visited = set()
    stack = [0]
    while stack:
        nodo = stack.pop()
        if nodo in visited:
            continue
        visited.add(nodo)
        contador = contador+1
        for vecino in adj[nodo]:
            if vecino not in visited:
                stack.append[vecino]
    return len(visited)



def pares(n, edges):
    adj = {}
    for num in range(n):
        adj[num] = []
    for i in edges:
        adj[i[0]].append(adj[i[1]])
        adj[i[1]].append(adj[i[0]])
    cantidadPorIsla = []
    visited = set()
    for i in range(n):
        if i in visited:
            continue
        contador = 0
        stack = [i]
        visited = [i]
        contador = contador + 1
        while stack:
            nodo = stack.pop()
            visited.add(nodo)
            for vecino in adj[nodo]:
                if vecino not in visited:
                    stack.append(nodo)
        if stack == []:
            cantidadPorIsla.append(contador)




    
