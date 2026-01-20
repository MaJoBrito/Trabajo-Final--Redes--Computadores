# modelo_red.py
import networkx as nx

class PaqueteEstadoEnlace:
    def __init__(self, origen, vecinos):
        self.origen = origen
        self.vecinos = vecinos

class Router:
    def __init__(self, nombre):
        self.nombre = nombre
        self.vecinos = {}

    def agregar_vecino(self, vecino, costo):
        self.vecinos[vecino] = costo

    def generar_paquete_estado_enlace(self):
        return PaqueteEstadoEnlace(self.nombre, self.vecinos)

class Red:
    def __init__(self):
        self.routers = {}

    def agregar_router(self, nombre):
        if nombre not in self.routers:
            self.routers[nombre] = Router(nombre)

    def conectar_routers(self, nombre1, nombre2, costo):
        self.agregar_router(nombre1)
        self.agregar_router(nombre2)
        self.routers[nombre1].agregar_vecino(nombre2, costo)
        self.routers[nombre2].agregar_vecino(nombre1, costo)

    def recolectar_paquetes_estado(self):
        return [router.generar_paquete_estado_enlace() for router in self.routers.values()]

    def construir_topologia(self):
        grafo = {}
        paquetes = self.recolectar_paquetes_estado()
        for paquete in paquetes:
            origen = paquete.origen
            if origen not in grafo:
                grafo[origen] = {}
            for destino, costo in paquete.vecinos.items():
                grafo[origen][destino] = costo
                if destino not in grafo:
                    grafo[destino] = {}
                if origen not in grafo[destino]:
                    grafo[destino][origen] = costo
        return grafo

    def construir_grafo_networkx(self):
        G = nx.Graph()
        grafo = self.construir_topologia()
        for nodo, vecinos in grafo.items():
            for vecino, costo in vecinos.items():
                G.add_edge(nodo, vecino, weight=costo)
        return G

    def limpiar_red(self):
        self.routers.clear()
