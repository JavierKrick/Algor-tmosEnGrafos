import heapq
import sys
from collections import defaultdict

def ViajeIntergalagctico(nPlanetas, dictPortales, dictSetTiemposProhibidosPortales):
    
    distancias = {}
    heap = [(0, 1)]

    while heap:
        tiempo, planeta = heapq.heappop(heap)
        if planeta in distancias:
            continue
        
        distancias[planeta] = tiempo

        if planeta == nPlanetas:
            return tiempo
        
        tiempoAux = tiempo
    
        while tiempoAux in dictSetTiemposProhibidosPortales[planeta]:
            tiempoAux = tiempoAux + 1





        for vecino, tiempo_viaje in dictPortales[planeta].items():
            if vecino not in distancias:
                tiempoNuevo = tiempoAux + tiempo_viaje
                heapq.heappush(heap,(tiempoNuevo,vecino))
    
    return -1


def main():

    nPlanetas, mPortales = map(int, sys.stdin.readline().split())

    dictPortales = defaultdict(dict)
    

    dictEsperasPortales = {}

    for _ in range(mPortales):
        plneta1, planeta2, tiempo = map(int, sys.stdin.readline().split())
        
        dictPortales[plneta1][planeta2] = tiempo
        dictPortales[planeta2][plneta1] = tiempo

    for i in range(nPlanetas):
        planeta_actual = i + 1 
        
        linea = sys.stdin.readline().split()
        


        tiempos_prohibidos = set(map(int, linea[1:]))
        dictEsperasPortales[planeta_actual] = tiempos_prohibidos

    print(ViajeIntergalagctico(nPlanetas, dictPortales, dictEsperasPortales))


if __name__ == "__main__":
    main()