from PyQt6 import QtWidgets, QtCore

class Ui_FormIngresoTabla(object):
    def setupUi(self, FormIngresoTabla):
        FormIngresoTabla.setWindowTitle("Ingreso de Tabla de Enrutamiento")
        FormIngresoTabla.resize(500, 400)

        self.verticalLayout = QtWidgets.QVBoxLayout(FormIngresoTabla)

        self.tableWidget = QtWidgets.QTableWidget(0, 3)
        self.tableWidget.setHorizontalHeaderLabels(["Router", "Vecino", "Costo"])
        self.verticalLayout.addWidget(self.tableWidget)

        self.btnAgregarFila = QtWidgets.QPushButton("Agregar Fila")
        self.btnGuardar = QtWidgets.QPushButton("Guardar Datos")
        self.verticalLayout.addWidget(self.btnAgregarFila)
        self.verticalLayout.addWidget(self.btnGuardar)
