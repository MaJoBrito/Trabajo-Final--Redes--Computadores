# Controladores/MainWindowController.py
from PyQt6.QtWidgets import QMainWindow
from Vistas.VistaMenu import Ui_MainWindowMenu
from Controladores.ControladorCRC import ventanaCRC
from Controladores.ControladorHamming import ventanaHamming
from Controladores.ControladorArbolPrim import ventanaArbolPrimo
from Controladores.ControladorTopologia import ventanaTopologia
from Controladores.ControladorDijisktra import ventanaDijisktra
from Controladores.ControladorVD import ventanaVD

class ventanaPrincipal(QMainWindow, Ui_MainWindowMenu):
    def __init__(self, modeloCRC, modeloGAP, modeloTopologia, modeloDijisktra, modeloVD, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.modeloCRC = modeloCRC
        self.modeloGAP = modeloGAP
        self.modeloTopologia = modeloTopologia
        self.modeloDijisktra = modeloDijisktra
        self.modeloVD = modeloVD

        self.btnCRC.clicked.connect(self.algoritmo_CRC)
        self.btnHamming.clicked.connect(self.algoritmo_hamming)
        self.btnArbol.clicked.connect(self.algoritmo_arbol)
        self.btnTopologia.clicked.connect(self.algoritmo_Topologia)
        self.btnDijkstra.clicked.connect(self.algoritmo_Dijsktra)
        self.btnVD.clicked.connect(self.algoritmo_VD)

    def algoritmo_CRC(self):
        self.v1 = ventanaCRC(self.modeloCRC)
        self.v1.show()

    def algoritmo_hamming(self):
        self.v1 = ventanaHamming()
        self.v1.show()

    def algoritmo_arbol(self):
        self.v1 = ventanaArbolPrimo(self.modeloGAP)
        self.v1.show()

    def algoritmo_Topologia(self):
        self.v1 = ventanaTopologia(self.modeloTopologia)
        self.v1.show()

    def algoritmo_Dijsktra(self):
        self.v1 = ventanaDijisktra(self.modeloDijisktra)
        self.v1.show()

    def algoritmo_VD(self):
        self.v1 = ventanaVD(self.modeloVD)
        self.v1.show()
