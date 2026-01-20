# model.py

from copy import deepcopy

class modeloVD:
    def __init__(self):
        self.grafo = {}
        self.nodos = []
    def set_grafo(self,grafo):
        self.grafo = grafo
        self.nodos = list(grafo.keys())

    def inicializar_tablas(self):
        distancias = {
            nodo: {destino: float('inf') for destino in self.nodos}
            for nodo in self.nodos
        }
        siguientes = {
            nodo: {destino: None for destino in self.nodos}
            for nodo in self.nodos
        }

        for nodo in self.nodos:
            distancias[nodo][nodo] = 0
            siguientes[nodo][nodo] = nodo
            for vecino, peso in self.grafo[nodo].items():
                distancias[nodo][vecino] = peso
                siguientes[nodo][vecino] = vecino

        return distancias, siguientes

    def vector_distancia(self):
        distancias, siguientes = self.inicializar_tablas()
        iteraciones = []

        actualizado = True
        while actualizado:
            actualizado = False
            snapshot = {
                nodo: {
                    destino: (distancias[nodo][destino],
                              siguientes[nodo][destino])
                    for destino in self.nodos
                } for nodo in self.nodos
            }
            iteraciones.append(deepcopy(snapshot))

            for nodo in self.nodos:
                for destino in self.nodos:
                    for vecino in self.grafo[nodo]:
                        peso_hacia_vecino = self.grafo[nodo][vecino]
                        distancia_vecino_destino = distancias[vecino][destino]
                        nuevo_costo = peso_hacia_vecino + distancia_vecino_destino

                        if nuevo_costo < distancias[nodo][destino]:
                            distancias[nodo][destino] = nuevo_costo
                            siguientes[nodo][destino] = vecino
                            actualizado = True

        return iteraciones

