from PyQt6.QtWidgets import QGraphicsLineItem, QGraphicsTextItem, QGraphicsSceneContextMenuEvent, QMenu, QInputDialog, QMessageBox
from PyQt6.QtGui import QPen, QFont, QColor
from PyQt6.QtCore import Qt, QPointF
import math

class Arista(QGraphicsLineItem):
    def __init__(self, origen, destino, peso):
        super().__init__()
        self.origen = origen
        self.destino = destino
        self.peso = peso

        self.colorDefecto = QColor("#222222FF")
        self.colorRestaltado = QColor("#2DDE84")
        self.anchoEstandar = 2
        self.anchoResaltado = 3

        self.setPen(QPen(self.colorDefecto, self.anchoEstandar))

        self.textoPeso = QGraphicsTextItem(str(self.peso), self)
        self.textoPeso.setFont(QFont("MS Sans Serif", 10))  # Igual que el nodo
        self.textoPeso.setDefaultTextColor(Qt.GlobalColor.black)  # Igual que el nodo

        self.actualizarLinea()

    #def actualizarLinea1(self):
    #    origen_pos = self.origen.pos()
    #    destino_pos = self.destino.pos()
    #
    #    # Vector de origen a destino
    #    vector = destino_pos - origen_pos
    #    distancia = (vector.x()**2 + vector.y()**2) ** 0.5

    #    if distancia == 0:
    #        return  # Evitar división por cero

    #    # Normalizar vector
    #    direccion = vector / distancia

    #    # Radio del nodo (asumiendo que es un atributo)
    #    radio_origen = self.origen.radio
    #    radio_destino = self.destino.radio

    #    # Nuevo punto inicio y fin desplazado al borde
    #    punto_inicio = origen_pos + direccion * radio_origen
    #    punto_fin = destino_pos - direccion * radio_destino

    #    self.actualizarTexto(punto_inicio, punto_fin)

    #    self.setLine(punto_inicio.x(), punto_inicio.y(), punto_fin.x(), punto_fin.y())

    def actualizarLinea(self):
        origen_pos = self.origen.pos()
        destino_pos = self.destino.pos()

        dx = destino_pos.x() - origen_pos.x()
        dy = destino_pos.y() - origen_pos.y()
        distancia = math.hypot(dx, dy)

        if distancia == 0:
            return  # evitar división por cero

        # Crear vector dirección como QPointF unitario
        direccion = QPointF(dx / distancia, dy / distancia)

        # Radio de los nodos
        radio_origen = self.origen.radio
        radio_destino = self.destino.radio

        # Calcular desplazamientos desde el centro del nodo
        desplazamiento_origen = QPointF(direccion.x() * radio_origen, direccion.y() * radio_origen)
        desplazamiento_destino = QPointF(direccion.x() * radio_destino, direccion.y() * radio_destino)

        # Puntos finales de la línea
        punto_inicio = origen_pos + desplazamiento_origen
        punto_fin = destino_pos - desplazamiento_destino

        # Dibujar la línea
        self.setLine(punto_inicio.x(), punto_inicio.y(), punto_fin.x(), punto_fin.y())

        # Dibujar el texto
        self.actualizarTexto(punto_inicio, punto_fin)

    def actualizarTexto(self, punto_inicio, punto_fin):
        # Calcular punto medio entre punto_inicio y punto_fin
        mid_x = (punto_inicio.x() + punto_fin.x()) / 2
        mid_y = (punto_inicio.y() + punto_fin.y()) / 2

        # Desplazar el texto un poco hacia arriba (o hacia donde prefieras)
        offset_y = -15  # Puedes ajustar este valor para que quede bien visualmente

        # Ajustar la posición del texto (centrado horizontalmente)
        # Para centrar horizontalmente, compensamos la mitad del ancho del texto
        bounding_rect = self.textoPeso.boundingRect()
        texto_x = mid_x - bounding_rect.width() / 2
        texto_y = mid_y + offset_y

        self.textoPeso.setPos(texto_x, texto_y)

    def contextMenuEvent(self, event: QGraphicsSceneContextMenuEvent):
        menu = QMenu()
        accionActualizarPeso = menu.addAction("Actualizar Peso de la Arista")
        accionEliminar = menu.addAction("Eliminar Arista")

        accion = menu.exec(event.screenPos())
        if accion == accionActualizarPeso:
            self.actualizarPeso()
        elif accion == accionEliminar:
            self.eliminar()


    def actualizarPeso(self):
        nuevoPeso, ok = QInputDialog.getDouble(None, "Peso de la Arista", "Ingrese el peso:", value=self.peso, decimals=2)
        if ok:
            self.peso = nuevoPeso
            self.textoPeso.setPlainText(str(self.peso))

    def resaltar(self, activo=True):
        self.setPen(QPen(self.colorRestaltado, self.anchoResaltado)) if activo else self.setPen(QPen(self.colorDefecto, self.anchoEstandar))
        self.update()  # fuerza repintad

    def resaltarResultado(self):
        self.colorDefecto = self.colorRestaltado
        self.anchoEstandar = self.anchoResaltado
        self.setPen(QPen(self.colorDefecto, self.anchoEstandar))
        self.update()  # fuerza repintad

    def eliminar(self):
        confirmacion = QMessageBox.question(
            None,
            "Confirmar eliminación",
            f"¿Deseas eliminar esta arista con peso {self.peso}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if confirmacion == QMessageBox.StandardButton.Yes:
            # Eliminar la arista de ambos nodos
            if self in self.origen.aristas:
                self.origen.aristas.remove(self)
            if self in self.destino.aristas:
                self.destino.aristas.remove(self)
            self.scene().removeItem(self)