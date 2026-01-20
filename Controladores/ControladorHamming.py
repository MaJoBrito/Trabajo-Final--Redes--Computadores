import random

from PyQt6 import QtWidgets
from PyQt6.QtGui import QStandardItemModel, QStandardItem, QColor, QFont
from PyQt6.QtWidgets import QHeaderView

from Modelos.ModeloHamming import HammingModelo
from Vistas.VistaHamming import Ui_FormHamming


##ALGORITMO HAMMING
class ventanaHamming(QtWidgets.QMainWindow,Ui_FormHamming):
    def __init__(self,parent=None):
        super(ventanaHamming,self).__init__(parent)
        self.setupUi(self)

        self.btnSimular.clicked.connect(self.ejecutar)


    def ejecutar(self):
        trama_original = self.txtDatosEnviados.text().strip()

        if not trama_original:
            QtWidgets.QMessageBox.warning(self, "Advertencia", "Debe ingresar datos binarios para simular.")
            return

        if not all(bit in "01" for bit in trama_original):
            QtWidgets.QMessageBox.critical(self, "Error", "Los datos enviados solo deben contener bits binarios (0 o 1).")
            return

        modelo_sano = HammingModelo(trama_original)
        codigo_sano = modelo_sano.calcular_hamming()

        #trama_con_error = self._introducir_error(trama_original)
        if not self.txtBitError.text().strip():
            tabla = self.generar_tabla_hamming(codigo_sano)
            self.cargar_tabla_hamming(tabla)

            texto_resultado = (
                f"Mensaje original:        {trama_original}\n"
                f"Código Hamming generado: {codigo_sano}\n"
                "\nNo se introdujo ningún error, por lo tanto no se realizó corrección."
            )
            self.txtResultado.setPlainText(texto_resultado)
            return

        trama_con_error = self._introducir_errorManual(trama_original)
        modelo_errado = HammingModelo(trama_con_error)
        codigo_errado = modelo_errado.calcular_hamming()

        trama_corregida, mensaje_recuperado, bit_errado, posicion_error, paridades_diferentes = self._corregir_error(codigo_errado, codigo_sano)
        # Mostrar tabla de pasos
        tabla = self.generar_tabla_hamming(codigo_errado)
        self.cargar_tabla_hamming(tabla)

        self.mostrar_resultados(codigo_errado, trama_corregida, trama_original,trama_con_error, codigo_sano, bit_errado, posicion_error, paridades_diferentes,mensaje_recuperado)

    def _introducir_error(self, trama: str) -> str:
        posicion = random.randint(0, len(trama) - 1)
        bit_errado = '1' if trama[posicion] == '0' else '0'
        trama_errada = trama[:posicion] + bit_errado + trama[posicion + 1:]
        print(f"[DEBUG] Error introducido en la posición {posicion}: {trama} → {trama_errada}")
        return trama_errada

    def _introducir_errorManual(self, trama: str) -> str:
        try:
            posicion = int(self.txtBitError.text().strip()) - 1
            if not 0 <= posicion < len(trama):
                raise ValueError
        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Índice inválido", "Ingrese una posición válida dentro del rango de la trama.")
            return trama  # Devuelve la misma sin error

        bit_errado = '1' if trama[posicion] == '0' else '0'
        trama_errada = trama[:posicion] + bit_errado + trama[posicion + 1:]
        print(f"[DEBUG] Error introducido en la posición {posicion}: {trama} → {trama_errada}")
        return trama_errada


    def _corregir_error(self, codigo_errado: str, codigo_sano: str):
        bits_errado = list(codigo_errado)
        bits_sano = list(codigo_sano)
        n = len(bits_errado)

        if len(bits_sano) != len(bits_errado):
            raise ValueError("Las tramas sana y errada deben tener la misma longitud")

        posicion_error = 0
        paridades_diferentes = []  # NUEVO

        for i in range(1, n + 1):
            if self._es_potencia_de_dos(i):
                if bits_errado[i - 1] != bits_sano[i - 1]:
                    paridades_diferentes.append(i)
                    posicion_error += i

        bit_errado = None
        if 0 < posicion_error <= n:
            bit_errado = bits_errado[posicion_error - 1]
            bits_errado[posicion_error - 1] = '1' if bits_errado[posicion_error - 1] == '0' else '0'

        datos_recuperados = ""
        for i in range(1, n + 1):
            if not self._es_potencia_de_dos(i):
                datos_recuperados += bits_errado[i - 1]

        trama_corregida = "".join(bits_errado)
        return trama_corregida, datos_recuperados, bit_errado, posicion_error, paridades_diferentes



    def generar_tabla_hamming(self, codigo: str):
        tabla = []
        posiciones = [str(i) for i in range(1, len(codigo) + 1)]
        bits = list(codigo)

        # Primera fila: posición
        tabla.append(("Posición", posiciones))
        # Segunda fila: valor en cada posición
        tabla.append(("Valor", bits))

        r = 0
        while (2 ** r) <= len(codigo):
            r += 1

        for i in range(r):
            pos = 2 ** i
            cobertura = []
            for j in range(1, len(codigo) + 1):
                if j & pos:
                    cobertura.append(codigo[j - 1])
                else:
                    cobertura.append("")
            tabla.append((f"2^{i} (bit {pos})", cobertura))
        return tabla

    def _es_potencia_de_dos(self, x):
        return x and not (x & (x - 1))



    def mostrar_resultados(self, trama_codificada, trama_corregida, mensaje_original,trama_con_error, trama_sana, bit_errado, posicion_error, paridades_diferentes,mensaje_recuperado):
        texto_resultado = (
            f"Mensaje original:              {mensaje_original}\n"
            f"Trama codificada (sana):       {trama_sana}\n"
            f"Trama (Con error):             {trama_con_error}\n"
            f"Trama con error inducido:      {trama_codificada}\n"
        )
        if posicion_error > 0:
            texto_resultado += (
                f"\nError detectado:\n"
                f"- Posiciones de paridad con diferencia: {paridades_diferentes}\n"
                f"- Suma de paridades (posición de error): {posicion_error}\n"
                f"- Trama corregida:\t {trama_corregida}\n"
            )
        else:
            texto_resultado += (
                "\nNo se detectaron errores.\n"
                f"Trama corregida:              {trama_corregida} (igual a original)\n"
            )

        texto_resultado += f"\nDatos corregidos/recuperados: {mensaje_original if posicion_error == 0 else mensaje_recuperado}"

        self.txtResultado.setPlainText(texto_resultado)


    def cargar_tabla_hamming(self, tabla_datos):
        model = QStandardItemModel()

        for fila_idx, (etiqueta, valores) in enumerate(tabla_datos):
            item_etiqueta = QStandardItem(etiqueta.strip())
            es_fila_posicion = etiqueta.strip().lower() == "posición"

            if es_fila_posicion:
                item_etiqueta.setBackground(QColor("#B3E5FC"))

            model.setItem(fila_idx, 0, item_etiqueta)

            for col_idx, valor in enumerate(valores):
                item = QStandardItem(str(valor))

                if es_fila_posicion:
                    item.setBackground(QColor("#B3E5FC"))

                    try:
                        posicion = int(valor)
                        if self._es_potencia_de_dos(posicion):
                            item.setForeground(QColor("#0D47A1"))  # azul oscuro
                            font = QFont()
                            font.setBold(True)
                            item.setFont(font)
                    except ValueError:
                        pass  # Ignorar valores no enteros

                model.setItem(fila_idx, col_idx + 1, item)

        self.tblHamming.setModel(model)
        header = self.tblHamming.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tblHamming.resizeRowsToContents()



