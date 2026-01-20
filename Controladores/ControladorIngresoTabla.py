from PyQt6.QtWidgets import QDialog, QMessageBox
from Vistas.VentanaIngresoTabla import Ui_FormIngresoTabla

class ventanaIngresoTabla(QDialog, Ui_FormIngresoTabla):
    def __init__(self, modelo, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.modelo = modelo
        self.btnAgregarFila.clicked.connect(self.agregar_fila)
        self.btnGuardar.clicked.connect(self.guardar_datos)

    def agregar_fila(self):
        self.tableWidget.insertRow(self.tableWidget.rowCount())

    def guardar_datos(self):
        self.modelo.limpiar_red()

        for fila in range(self.tableWidget.rowCount()):
            router = self.tableWidget.item(fila, 0)
            vecino = self.tableWidget.item(fila, 1)
            costo = self.tableWidget.item(fila, 2)

            if router and vecino and costo:
                try:
                    self.modelo.conectar_routers(
                        router.text().strip(),
                        vecino.text().strip(),
                        int(costo.text().strip())
                    )
                except ValueError:
                    QMessageBox.warning(self, "Error", f"Costo inválido en la fila {fila+1}")
                    return
        self.accept()
