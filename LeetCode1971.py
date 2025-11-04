
def canVisitAllRooms(rooms):
    #Pienso DFS
    # rooms es la list de adyacencia
    stack = [0]
    visited = set()

    while stack:
        nodo = stack.pop()
        if nodo in visited:
            continue
        visited.add(nodo)
        for vecino in rooms[nodo]:
            if nodo not in visited:
                stack.append(vecino)
    return len(visited)==len(rooms)


canVisitAllRooms([[1],[2],[3],[]])