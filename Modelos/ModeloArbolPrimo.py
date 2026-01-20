import heapq

class GrafoAP:
    def __init__(self):
        self.vertices = {}

    def cargar_desde_diccionario(self, diccionario):
        self.vertices.clear()
        for origen, adyacentes in diccionario.items():
            self.vertices[origen] = []
            for destino, peso in adyacentes.items():
                self.vertices[origen].append((peso, destino))


    def prim(self, inicio):
        visitados = set()
        arbol_minimo = []
        cola = []

        visitados.add(inicio)
        for peso, vecino in self.vertices[inicio]:
            heapq.heappush(cola, (peso, inicio, vecino))

        while cola:
            peso, origen, destino = heapq.heappop(cola)
            if destino not in visitados:
                visitados.add(destino)
                arbol_minimo.append((origen, destino, peso))
                for sig_peso, sig_vecino in self.vertices[destino]:
                    if sig_vecino not in visitados:
                        heapq.heappush(cola, (sig_peso, destino, sig_vecino))
        return arbol_minimo

    def obtener_vertices(self):
        return self.vertices

    def limpiar_grafo(self):
        self.vertices.clear()
