


from collections import deque 
def maquinaMisteriosa(n, m):
    
    queue = deque([n]) 
    contador = {}
    contador[n] = 0
    visited = set()

    if n > m:
        cont = 0
        while n > m:
            n = n-1
            cont = cont+1

        return cont



    while queue:
        
        nodo = queue.popleft()
        
        if nodo == m:
            return contador[m] 
        
        visited.add(nodo)
        
        opciones = [nodo*2, nodo-1]

        for opcion in opciones:
            
            if opcion not in visited and opcion > 0 and opcion < 2*m:
                queue.append(opcion)
                contador[opcion] = contador[nodo]+1
                visited.add(opcion)


def main():

    linea = input()
        
    partes = linea.split()
    
    n = int(partes[0])
    m = int(partes[1])

    res = maquinaMisteriosa(n, m)
    print(res)

if __name__ == "__main__":
    main()