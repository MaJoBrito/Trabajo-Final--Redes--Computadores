from PyQt6 import QtWidgets

from Controladores.ControladorGrafo import VentanaGrafo
from Vistas.VistaVD import Ui_FormVectorDistancia, GraphCanvasVD
from Controladores.ModeloVectorDistancia import ModeloVectorDistancia

class ventanaVD(QtWidgets.QMainWindow, Ui_FormVectorDistancia):
    def __init__(self, modelo, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.modelo = modelo

        self.btnCargarGrafo.clicked.connect(self.cargar)
        self.btnEnrutamiento.clicked.connect(self.mostrar_iteraciones)
        self.canvasGrafo = GraphCanvasVD(parent=self.frameGrafo)
        self.verticalLayout.addWidget(self.canvasGrafo)

    def cargar(self):
        self.v1 = VentanaGrafo()
        self.v1.complex_signal.connect(self.actualizar_grafo)  # Conecta la señal a un método
        self.v1.show()
    def actualizar_grafo(self, grafo):
        self.modelo.set_grafo(grafo)
        self.canvasGrafo.draw_graph(grafo)

    def mostrar_iteraciones(self):
        iteraciones = self.modelo.vector_distancia()
        nodos = self.modelo.nodos

        modelo_tabla = ModeloVectorDistancia(iteraciones, nodos)
        self.tblResultados.setModel(modelo_tabla)

        header = self.tblResultados.horizontalHeader()
        for i in range(modelo_tabla.columnCount()):
            header.setSectionResizeMode(i, QtWidgets.QHeaderView.ResizeMode.Stretch)  # o ResizeToContents / Fixed

        # Opcional: ajustar altura de filas al contenido
        self.tblResultados.resizeRowsToContents()