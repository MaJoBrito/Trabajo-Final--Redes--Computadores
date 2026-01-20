# main.py
from PyQt6.QtWidgets import QApplication
from Controladores.ControladorMenu import ventanaPrincipal
from Modelos.ModeloCRC import ModeloCRC
from Modelos.ModeloArbolPrimo import GrafoAP
from Modelos.ModeloTopologia import Red
from Modelos.ModeloDijkstra import Dijkstra
from Modelos.ModeloVD import modeloVD
import sys

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Crear modelos
    modelo_crc = ModeloCRC()
    modelo_ap = GrafoAP()
    modelo_topologia = Red()
    modelo_Dijisktra = Dijkstra()
    modelo_VD= modeloVD()

    ventana = ventanaPrincipal(modelo_crc, modelo_ap, modelo_topologia, modelo_Dijisktra, modelo_VD)
    ventana.show()

    sys.exit(app.exec())
