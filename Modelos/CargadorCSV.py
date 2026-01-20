import csv
from PyQt6.QtWidgets import QFileDialog, QMessageBox

class CargadorCSV:
    @staticmethod
    def cargarCSV(parent, funcion_agregar_arista, funcion_limpiar):
        archivo, _ = QFileDialog.getOpenFileName(parent, "Seleccionar archivo CSV", "", "CSV Files (*.csv)")
        if not archivo:
            return False

        try:
            with open(archivo, newline='') as csvfile:
                # Detectar delimitador automáticamente
                muestra = csvfile.read(1024)
                csvfile.seek(0)
                dialecto = csv.Sniffer().sniff(muestra, delimiters=",;")
                lector = csv.DictReader(csvfile, dialect=dialecto)

                funcion_limpiar()
                for fila in lector:
                    origen = fila['origen']
                    destino = fila['destino']
                    peso = int(fila['peso'])
                    funcion_agregar_arista(origen, destino, peso)

            return True
        except Exception as e:
            QMessageBox.critical(parent, "Error", f"No se pudo cargar el archivo:\n{str(e)}")
            return False
