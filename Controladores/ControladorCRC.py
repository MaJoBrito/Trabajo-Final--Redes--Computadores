from Vistas.VistaCRC import Ui_FormCRC
from PyQt6 import QtCore, QtWidgets

#### ALGORITMO CRC
class ventanaCRC(QtWidgets.QMainWindow,Ui_FormCRC):
    def __init__(self,modelo,parent=None):
        super(ventanaCRC,self).__init__(parent)
        self.setupUi(self)
        self.modelo = modelo

        self.btnCalcular.clicked.connect(self.ejecutar)

    def ejecutar(self):
        mensaje = self.txtTrama.text().strip()
        generador = self.txtGenerador.text().strip()

        if not mensaje or not generador:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Debe ingresar tanto la trama como el generador.")
            return

        if not all(bit in "01" for bit in mensaje):
            QtWidgets.QMessageBox.critical(self, "Error", "La trama solo debe contener bits binarios (0 o 1).")
            return

        if not all(bit in "01" for bit in generador):
            QtWidgets.QMessageBox.critical(self, "Error", "El generador solo debe contener bits binarios (0 o 1).")
            return

        mensaje_extendido = mensaje + "0" * (len(generador) - 1)
        pasos, residuo = self.modelo.division_binaria(mensaje_extendido, generador)
        trama_transmitida = mensaje + residuo
        self.mostrar_resultados(mensaje, generador, mensaje_extendido, pasos, residuo, trama_transmitida)
        self.verificacion(trama_transmitida,generador)

    def mostrar_resultados(self, mensaje, generador, mensaje_extendido, pasos, residuo, trama_transmitida):
        resultado = []
        resultado.append("Código de Redundancia Cíclica (CRC)\n")
        resultado.append(f"M(X) Trama:            {mensaje}")
        resultado.append(f"G(X) Generador:        {generador}")
        resultado.append(f"Mensaje + ceros:       {mensaje_extendido}\n")
        resultado.append("División paso a paso:")
        for i, (dividendo, resultado_xor) in enumerate(pasos):
            operador = generador if dividendo[0] == '1' else '0' * len(generador)
            resultado.append(f"Paso {i + 1:<2}: {dividendo} XOR {operador} = {resultado_xor}")

        self.txtResultado.setPlainText('\n'.join(resultado))
        self.txtResiduo.setText(f"{residuo}")
        self.txtTramaTransmitida.setText(f"{trama_transmitida}")

    def verificacion(self, trama, generador):
        pasos, residuo = self.modelo.division_binaria(trama, generador)

        resultado = []
        resultado.append("Verificacion del CRC\n")
        resultado.append(f"M(X) Trama Transmitida:{trama}")
        resultado.append(f"G(X) Generador:        {generador}\n")
        resultado.append("División paso a paso:")
        for i, (dividendo, resultado_xor) in enumerate(pasos):
            operador = generador if dividendo[0] == '1' else '0' * len(generador)
            resultado.append(f"Paso {i + 1:<2}: {dividendo} XOR {operador} = {resultado_xor}")
        resultado.append(f"Residuo obtenido: {residuo}")

        self.txt_Verificacion.setPlainText('\n'.join(resultado))


