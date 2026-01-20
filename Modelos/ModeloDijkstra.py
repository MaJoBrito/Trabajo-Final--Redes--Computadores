import heapq


class Dijkstra:
    def __init__(self):
        self.grafo = {}

    def set_grafo(self, grafo):
        self.grafo = grafo

    def calcular_camino(self, origen):
        import heapq

        distancias = {nodo: float('inf') for nodo in self.grafo}
        anteriores = {nodo: None for nodo in self.grafo}
        distancias[origen] = 0

        visitados = set()
        heap = [(0, origen)]

        historial = []  # lista para guardar pasos

        while heap:
            distancia_actual, nodo_actual = heapq.heappop(heap)
            if nodo_actual in visitados:
                continue
            visitados.add(nodo_actual)

            paso = {"distancias": {}}  # paso actual

            for vecino, peso in self.grafo[nodo_actual].items():
                if vecino in visitados:
                    continue
                nueva_distancia = distancia_actual + peso
                if nueva_distancia < distancias[vecino]:
                    distancias[vecino] = nueva_distancia
                    anteriores[vecino] = nodo_actual
                    heapq.heappush(heap, (nueva_distancia, vecino))
                    paso["distancias"][vecino] = (nueva_distancia, nodo_actual)

            if paso["distancias"]:
                historial.append(paso)

        return distancias, anteriores, historial
    def reconstruir_camino(self, destino, anteriores):
        camino = []
        actual = destino
        while actual is not None:
            camino.insert(0, actual)
            actual = anteriores[actual]
        return camino

