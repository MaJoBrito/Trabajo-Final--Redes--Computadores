import string

from PyQt6.QtWidgets import QGraphicsScene, QInputDialog, QGraphicsTextItem, QMessageBox
from PyQt6.QtGui import QTransform
import sys
import os
# Añadir el directorio raíz del proyecto al path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from Modelos.Grafo.Nodo import Nodo
from Modelos.Grafo.Arista import Arista
class EscenaGrafo(QGraphicsScene):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setSceneRect(0, 0, 800, 600)  # Define el área lógica de la escena
        self.nodos = []
        self.aristas = []
        self.modo = 1
        self.nodoInicio = None
    def setModo(self, modo):
        self.modo = modo
        print(self.modo)

    def mouseDoubleClickEvent(self, event):
        print(event)
        if self.modo == 1:
            self.agregarNodo(event)
        if self.modo == 2:  # agregar arista
            self.agregarArista(event)

        super().mouseDoubleClickEvent(event)

    def desactivarResaltados(self):
        # Desactivar el resaltado de todos los elementos
        for nodo in self.nodos:
            nodo.resaltar(False)
        for arista in self.aristas:
            arista.resaltar(False)

    def mousePressEvent(self, event):
        item = self.itemAt(event.scenePos(), QTransform())

        # Si se hace clic sobre el texto, obtener el elemnento padre
        if isinstance(item, QGraphicsTextItem):
            item = item.parentItem()

        self.desactivarResaltados()

        # Activar el resaltado solo si se hizo clic en un nodo/arista
        if isinstance(item, Nodo) or isinstance(item, Arista):
            item.resaltar(True)

        self.lastClickPos = event.scenePos()
        super().mousePressEvent(event)

    def agregarNodo(self, event):
        pos = event.scenePos()
        letras = string.ascii_uppercase  # 'A' a 'Z'

        if len(self.nodos) < len(letras):
            nombre = letras[len(self.nodos)]
        else:
            # Si se pasan las 26 letras, usar combinaciones como AA, AB, etc.
            index = len(self.nodos)
            nombre = ''
            while index >= 0:
                nombre = letras[index % 26] + nombre
                index = index // 26 - 1
                if index < 0:
                    break

        nodo = Nodo(pos.x(), pos.y(), nombre=nombre)
        self.addItem(nodo)
        self.nodos.append(nodo)

    def renombrarNodo(self, nodo):
        nuevo_nombre, ok = QInputDialog.getText(None, "Renombrar Nodo", "Nuevo nombre:", text=nodo.nombre)
        if ok and nuevo_nombre:
            nodo.nombre = nuevo_nombre
            nodo.texto.setPlainText(nuevo_nombre)

    def agregarArista(self, event):
        item = self.itemAt(self.lastClickPos, QTransform())
        item = self.obtenerPadreDesdeItem(item)

        if isinstance(item, Nodo):
            if self.nodoInicio is None:
                self.nodoInicio = item
                item.resaltar(True)
            else:
                if self.nodoInicio == item:
                    print("No se puede conectar el nodo consigo mismo.")
                    self.nodoInicio.resaltar(False)
                    self.nodoInicio = None
                    return

                peso, ok = QInputDialog.getDouble(None, "Peso de la Arista", "Ingrese el peso: ", decimals=2)
                if ok:
                    arista = Arista(self.nodoInicio, item, peso)
                    self.addItem(arista)
                    self.aristas.append(arista)

                    self.nodoInicio.add_arista(arista)
                    item.add_arista(arista)

                    print(f"Arista creada: {self.nodoInicio.nombre} -> {item.nombre} ({peso})")
                self.nodoInicio.resaltar(False)
                self.nodoInicio = None
        else:
            # Solo si no es un nodo, propaga el evento
            super().mousePressEvent(event)

    def editarPeso(self, arista):
        nuevoPeso, ok = QInputDialog.getDouble(None, "Peso de la Arista", "Ingrese el peso:", value=arista.peso, decimals=2)
        if ok:
            arista.peso = nuevoPeso
            arista.textoPeso.setPlainText(str(arista.peso))

    def obtenerPadreDesdeItem(self, item):
        if isinstance(item, QGraphicsTextItem):
            item = item.parentItem()
            return item
        else:
            return item

    def eliminarNodo(self, nodo, preguntar=True):
        confirmacion = QMessageBox.StandardButton.Yes
        if preguntar:
            confirmacion = QMessageBox.question(
                None,
                "Confirmar eliminación",
                f"¿Estás seguro de eliminar el nodo '{nodo.nombre}'?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
        if confirmacion == QMessageBox.StandardButton.Yes:
            # Eliminar aristas conectadas
            aristas_conectadas = [arista for arista in self.aristas
                                  if arista.origen == nodo or arista.destino == nodo]
            for arista in aristas_conectadas:
                self.eliminarArista(arista, preguntar=False)

            self.nodos.remove(nodo)
            self.removeItem(nodo)

    def eliminarArista(self, arista, preguntar=True):
        confirmacion = QMessageBox.StandardButton.Yes
        if preguntar:
            confirmacion = QMessageBox.question(
                None,
                "Confirmar eliminación",
                f"¿Estás seguro de eliminar la arista entre '{arista.origen.nombre}' y '{arista.destino.nombre}'?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
        if confirmacion == QMessageBox.StandardButton.Yes:
            self.removeItem(arista)
            if arista in self.aristas:
                self.aristas.remove(arista)
            if hasattr(arista.origen, 'aristas') and arista in arista.origen.aristas:
                arista.origen.aristas.remove(arista)
            if hasattr(arista.destino, 'aristas') and arista in arista.destino.aristas:
                arista.destino.aristas.remove(arista)

    def limpiarGrafo(self):
        confirmacion = QMessageBox.question(
            None,
            "Confirmar eliminación Grafo",
            f"¿Estás seguro de eliminar el grafo actual?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if confirmacion == QMessageBox.StandardButton.Yes:
            for nodo in self.nodos[:]:  # <--- copia superficial de la lista
                self.eliminarNodo(nodo, preguntar=False)

    def resaltarResultado(self, nodosOrdenados):
        self.desactivarResaltados()

        for i in range(len(nodosOrdenados) - 1):
            origen = nodosOrdenados[i]
            destino = nodosOrdenados[i+1]
            print("origen: ", origen)
            print("destino: ", destino)

            for nodo in self.nodos:
                if nodo.nombre == origen or nodo.nombre == destino:
                    nodo.resaltarResultado()

            for arista in self.aristas:
                if (arista.origen.nombre == origen and arista.destino.nombre == destino) or (arista.origen.nombre == destino and arista.destino.nombre == origen):
                    print("Arista " + arista.origen.nombre + "->" + arista.destino.nombre + " pintada")
                    arista.resaltarResultado()

    def resaltarResultadosConexiones(self, conexiones):
        self.desactivarResaltados()

        for conexion in conexiones:
            origen = conexion[0]
            destino = conexion[1]

            for nodo in self.nodos:
                if nodo.nombre == origen or nodo.nombre == destino:
                    nodo.resaltarResultado()

            for arista in self.aristas:
                if (arista.origen.nombre == origen and arista.destino.nombre == destino) or (arista.origen.nombre == destino and arista.destino.nombre == origen):
                    arista.resaltarResultado()

    def clonar(self):
        # Crear una nueva escena vacía
        nueva_escena = EscenaGrafo()

        # Diccionario para mapear nodos originales a nodos clonados
        mapa_nodos = {}

        # Clonar nodos
        for nodo in self.nodos:
            # Crear nuevo nodo con misma posición, radio y nombre
            nuevo_nodo = Nodo(nodo.pos().x(), nodo.pos().y(), nodo.radio, nodo.nombre)
            nueva_escena.addItem(nuevo_nodo)
            nueva_escena.nodos.append(nuevo_nodo)

            # Guardar mapeo para luego enlazar aristas
            mapa_nodos[nodo] = nuevo_nodo

        # Clonar aristas usando nodos clonados
        for arista in self.aristas:
            nuevo_origen = mapa_nodos[arista.origen]
            nuevo_destino = mapa_nodos[arista.destino]

            # Crear la nueva arista con nodos clonados y mismo peso
            nueva_arista = Arista(nuevo_origen, nuevo_destino, arista.peso)
            nueva_escena.addItem(nueva_arista)
            nueva_escena.aristas.append(nueva_arista)

            # Asociar la arista a los nodos correspondientes
            nuevo_origen.add_arista(nueva_arista)
            nuevo_destino.add_arista(nueva_arista)

        return nueva_escena

    def obtener_diccionario_grafo(self):
        grafo = {}

        for item in self.items():
            if isinstance(item, Arista):
                origen = item.origen.nombre
                destino = item.destino.nombre
                peso = item.peso

                if origen not in grafo:
                    grafo[origen] = {}
                if destino not in grafo:
                    grafo[destino] = {}

                # Grafo no dirigido
                grafo[origen][destino] = peso
                grafo[destino][origen] = peso

        # Ordenar las claves principales y las adyacentes
        grafo_ordenado = {
            clave: dict(sorted(valor.items(), key=lambda x: x[0]))
            for clave, valor in sorted(grafo.items(), key=lambda x: x[0])
        }
        return grafo_ordenado



