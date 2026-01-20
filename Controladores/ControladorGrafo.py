import os
import sys

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget, QButtonGroup

# Añadir el directorio raíz del proyecto al path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Modelos.Grafo.Grafo import EscenaGrafo
from Vistas.VistaGrafo import Ui_FormGrafo
from Modelos.CargadorCSV import CargadorCSV


class VentanaGrafo(QWidget):
    complex_signal = pyqtSignal(dict)
    def __init__(self):
        super().__init__()
        self.ui = Ui_FormGrafo()
        self.ui.setupUi(self)
        self.grafo = {}
        self.csv = CargadorCSV()

        self.scene = EscenaGrafo()
        self.ui.GVGrafo.setScene(self.scene)

        self.btnGroupModo = QButtonGroup(self)
        self.btnGroupModo.setExclusive(True)
        self.btnGroupModo.addButton(self.ui.btnAgregarNodos, 1)
        self.btnGroupModo.addButton(self.ui.btnAgregarAristas, 2)

        self.ui.btnAgregarNodos.toggled.connect(self.setModo)
        self.ui.btnAgregarAristas.toggled.connect(self.setModo)

        self.ui.btnLimpiar.clicked.connect(self.limpiarGrafo)
        self.ui.btnGuardarGrafo.clicked.connect(self.guardarGrafo)
        self.ui.toolButton.clicked.connect(self.leerCSV)
    def setModo(self):
        self.scene.setModo(self.btnGroupModo.checkedId())

    def limpiarGrafo(self):
        self.scene.limpiarGrafo()

    def guardarGrafo(self):
        self.grafo = self.scene.obtener_diccionario_grafo()
        self.complex_signal.emit(self.grafo)
        print(self.grafo)
        self.close()  # cerrar esta ventana después de guardar

    def leerCSV(self):
        self.csv.cargarCSV(
            parent=self,
            funcion_agregar_arista=self.agregar_arista,
            funcion_limpiar=self.scene.limpiarGrafo
        )
        self.complex_signal.emit(self.grafo)
        print(self.grafo)
        self.close()  # cerrar esta ventana después de guardar

    def agregar_arista(self, origen, destino, peso):

        # Asegurar que los nodos existen
        if origen not in self.grafo:
            self.grafo[origen] = {}
        if destino not in self.grafo:
            self.grafo[destino] = {}

        # Añadir la arista en ambas direcciones
        self.grafo[origen][destino] = peso
        self.grafo[destino][origen] = peso

        grafo_ordenado = {
            clave: dict(sorted(valor.items(), key=lambda x: x[0]))
            for clave, valor in sorted(self.grafo.items(), key=lambda x: x[0])
        }
        return grafo_ordenado


