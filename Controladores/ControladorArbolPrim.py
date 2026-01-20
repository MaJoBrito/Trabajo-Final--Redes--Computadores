from PyQt6 import QtWidgets
## ARBOL PRIMO
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar

from Controladores.ControladorGrafo import VentanaGrafo
from Vistas.VistaArbolPrimo import Ui_FormArbolPrimo, GraficadorPrim


class ventanaArbolPrimo(QtWidgets.QMainWindow,Ui_FormArbolPrimo):
    def __init__(self,modelo,parent=None):
        super(ventanaArbolPrimo,self).__init__(parent)
        self.setupUi(self)
        self.modelo = modelo

        self.btnSeleccionar.clicked.connect(self.cargar)
        self.btnGenerarGrafo.clicked.connect(self.mostrar_prim)
    def cargar(self):
        self.v1 = VentanaGrafo()
        self.v1.complex_signal.connect(self.recibir_grafo)
        self.v1.show()
    def recibir_grafo(self, grafo):
        self.modelo.cargar_desde_diccionario(grafo)
        print("Grafo recibido correctamente:")
        print(grafo)


    def mostrar_prim(self):
        if not self.modelo.vertices:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Primero cargue un grafo.")
            return

        origen = self.txtOrigen.text().strip()
        print("Vertices\n")
        print(self.modelo.vertices)

        if not origen:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Ingrese un nodo de inicio para el algoritmo de Prim.")
            return

        if origen not in self.modelo.vertices:
            QtWidgets.QMessageBox.critical(self, "Error", f"El nodo '{origen}' no existe en el grafo cargado.")
            return
        print("Aquí")

        arbol_mst = self.modelo.prim(origen)
        costo_total = sum(peso for _, _, peso in arbol_mst)
        # Limpiar el frameResult antes de agregar nuevos widgets
        for i in reversed(range(self.verticalLayout.count())):
            widget = self.verticalLayout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # Crear canvas y toolbar
        canvas = GraficadorPrim(self.modelo.vertices, arbol_mst)
        toolbar = NavigationToolbar(canvas, self.frameResult)

        self.verticalLayout.addWidget(toolbar)
        self.verticalLayout.addWidget(canvas)
        self.lblTTotal.setText(f"Costo total del árbol: {costo_total}")
