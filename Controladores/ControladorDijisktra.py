from Controladores.ControladorGrafo import VentanaGrafo
from Vistas.VistaDijkstra import Ui_FormDijkstra, GraphCanvas
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QTableWidgetItem, QHeaderView


class ventanaDijisktra(QtWidgets.QMainWindow,Ui_FormDijkstra):
    def __init__(self,modelo,parent=None):
        super(ventanaDijisktra,self).__init__(parent)
        self.setupUi(self)
        self.modelo = modelo

        self.btnCargarGrafo.clicked.connect(self.cargar)
        self.btnEncontrarCamino.clicked.connect(self.encontrarCamino)

        self.canvasGrafo = GraphCanvas(parent=self.frameGrafoOriginal)
        self.verticalLayout.addWidget(self.canvasGrafo)

        self.canvasRuta = GraphCanvas(parent=self.frameGrafoRuta)
        layoutRuta = QtWidgets.QVBoxLayout(self.frameGrafoRuta)
        layoutRuta.addWidget(self.canvasRuta)

    def cargar(self):
            self.v1 = VentanaGrafo()
            self.v1.complex_signal.connect(self.actualizar_grafo)  # Conecta la señal a un método
            self.v1.show()
    def actualizar_grafo(self, grafo):
        self.modelo.set_grafo(grafo)
        self.canvasGrafo.draw_graph(self.modelo.grafo)
    def encontrarCamino(self):
        if not hasattr(self, "v1") or not hasattr(self.v1, "grafo"):
            QtWidgets.QMessageBox.warning(self, "Error", "Primero debes cargar un grafo.")
            return

        origen = self.txtOrigen.text().strip()
        destino = self.txtDestino.text().strip()

        if origen not in self.modelo.grafo or destino not in self.modelo.grafo:
            QtWidgets.QMessageBox.warning(self, "Error", "Origen o destino no están en el grafo.")
            return

        distancias, anteriores, historial = self.modelo.calcular_camino(origen)
        camino = self.modelo.reconstruir_camino(destino, anteriores)
        if not camino or distancias[destino] == float("inf"):
            self.txtCaminoEncontrado.setText("Camino Encontrado: No hay camino disponible.")
        else:
            self.txtCaminoEncontrado.setText(f"Camino Encontrado: {' → '.join(camino)} (Distancia: {distancias[destino]})")

        self.canvasRuta.draw_graph(self.modelo.grafo, highlight_path=camino)  # Dibuja la ruta resaltada
        nodos = list(self.modelo.grafo.keys())
        self.mostrar_tabla_estilo_pasos(historial, nodos)
        self.mostrar_todos_los_caminos(origen)



    def mostrar_tabla_estilo_pasos(self, historial, nodos):
        self.tableWidget.clear()
        pasos = len(historial)
        self.tableWidget.setRowCount(len(nodos))
        self.tableWidget.setColumnCount(pasos + 1)

        self.tableWidget.setHorizontalHeaderItem(0, QTableWidgetItem("Vértice"))
        for i in range(1, pasos + 1):
            self.tableWidget.setHorizontalHeaderItem(i, QTableWidgetItem(f"Paso {i}"))

        for fila, nodo in enumerate(nodos):
            self.tableWidget.setItem(fila, 0, QTableWidgetItem(nodo))
            for paso_index, paso in enumerate(historial):
                if nodo in paso["distancias"]:
                    dist, pred = paso["distancias"][nodo]
                    texto = f"({dist}, {pred})"
                else:
                    texto = "*"
                self.tableWidget.setItem(fila, paso_index + 1, QTableWidgetItem(texto))

        self.tableWidget.resizeColumnsToContents()
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

    def mostrar_todos_los_caminos(self, origen):
        distancias, anteriores, _ = self.modelo.calcular_camino(origen)
        nodos = self.modelo.grafo.keys()

        self.tblCaminosEncontrados.clear()
        self.tblCaminosEncontrados.setRowCount(len(nodos))
        self.tblCaminosEncontrados.setColumnCount(3)

        self.tblCaminosEncontrados.setHorizontalHeaderItem(0, QTableWidgetItem(f"Destino desde {origen}"))
        self.tblCaminosEncontrados.setHorizontalHeaderItem(1, QTableWidgetItem("Distancia"))
        self.tblCaminosEncontrados.setHorizontalHeaderItem(2, QTableWidgetItem("Camino"))

        for fila, destino in enumerate(nodos):
            camino = self.modelo.reconstruir_camino(destino, anteriores)
            distancia = distancias[destino]

            self.tblCaminosEncontrados.setItem(fila, 0, QTableWidgetItem(destino))
            self.tblCaminosEncontrados.setItem(fila, 1, QTableWidgetItem("∞" if distancia == float('inf') else str(distancia)))

            if not camino or distancia == float('inf'):
                camino_str = "No disponible"
            else:
                camino_str = " → ".join(camino)

            self.tblCaminosEncontrados.setItem(fila, 2, QTableWidgetItem(camino_str))

        self.tblCaminosEncontrados.resizeColumnsToContents()
        header = self.tblCaminosEncontrados.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
