from PyQt6.QtCore import Qt, QAbstractTableModel, QModelIndex
from PyQt6.QtGui import QColor

class ModeloVectorDistancia(QAbstractTableModel):
    def __init__(self, iteraciones, nodos):
        super().__init__()
        self.iteraciones = iteraciones
        self.nodos = nodos
        self.filas = []
        self.generar_filas()

    def generar_filas(self):
        self.filas.clear()
        for i, snapshot in enumerate(self.iteraciones):
            for origen in self.nodos:
                self.filas.append(("titulo", i, origen, None, None, None))
                for destino in self.nodos:
                    distancia, salto = snapshot[origen][destino]
                    self.filas.append(("dato", i, origen, destino, distancia, salto if salto else "-"))
                self.filas.append(("separador", i, origen, None, None, None))

    def rowCount(self, parent=QModelIndex()):
        return len(self.filas)

    def columnCount(self, parent=QModelIndex()):
        return 4

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None

        tipo, iteracion, origen, destino, distancia, salto = self.filas[index.row()]
        col = index.column()

        if role == Qt.ItemDataRole.DisplayRole:
            if tipo == "titulo":
                return f"Iteración {iteracion+1} - Nodo {origen}:" if col == 0 else ""
            elif tipo == "dato":
                if col == 0:
                    return ""
                elif col == 1:
                    return destino
                elif col == 2:
                    return "∞" if distancia == float('inf') else str(distancia)
                elif col == 3:
                    return salto
            elif tipo == "separador":
                return ""

        if role == Qt.ItemDataRole.BackgroundRole:
            colores = [
                QColor(255, 230, 230),
                QColor(230, 255, 230),
                QColor(230, 230, 255),
                QColor(255, 255, 204),
                QColor(204, 255, 255),
            ]
            return colores[iteracion % len(colores)]

        return None

    def headerData(self, section, orientation, role=Qt.ItemDataRole.DisplayRole):
        if role != Qt.ItemDataRole.DisplayRole:
            return None
        if orientation == Qt.Orientation.Horizontal:
            headers = ["Iteración", "Destino", "Distancia", "Siguiente salto"]
            return headers[section]
        return str(section)
