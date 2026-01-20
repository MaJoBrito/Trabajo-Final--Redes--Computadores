from PyQt6.QtWidgets import QGraphicsItem, QGraphicsTextItem, QInputDialog, QGraphicsSceneContextMenuEvent, QMenu, QMessageBox
from PyQt6.QtGui import QBrush, QPen, QFont, QColor
from PyQt6.QtCore import QRectF, Qt

class Nodo(QGraphicsItem):
    def __init__(self, x, y, radio=25, nombre="Nodo"):
        super().__init__()
        self.setPos(x, y)
        self.radio = radio
        self.setFlags(
            QGraphicsItem.GraphicsItemFlag.ItemIsMovable |
            QGraphicsItem.GraphicsItemFlag.ItemSendsGeometryChanges |
            QGraphicsItem.GraphicsItemFlag.ItemIsSelectable
        )

        self.colorBordeEstandar = Qt.GlobalColor.black
        self.colorBordeResaltado = QColor("#2DDE84")
        self.anchoBordeEstandar = 2
        self.anchoBordeResaltado = 3

        self.nombre = nombre
        self.texto = QGraphicsTextItem(self.nombre, self)
        self.texto.setFont(QFont("MS Sans Serif", 10))
        self.texto.setDefaultTextColor(Qt.GlobalColor.black)
        self.texto.setPos(-10, -10)

        self.colorBorde = Qt.GlobalColor.black
        self.anchoBorde = self.anchoBordeEstandar

        self.aristas = []

    def boundingRect(self):
        return QRectF(-self.radio, -self.radio, 2*self.radio, 2*self.radio)

    def paint(self, painter, option, widget=None):
        painter.setBrush(QBrush(QColor("#ADD8E6")))
        painter.setPen(QPen(self.colorBorde, self.anchoBorde))
        painter.drawEllipse(self.boundingRect())

    def cambiar_nombre(self, nuevoNombre):
        self.nombre = nuevoNombre
        self.texto.setPlainText(nuevoNombre)

    def add_arista(self, arista):
        self.aristas.append(arista)

    def itemChange(self, change, value):
        if change == QGraphicsItem.GraphicsItemChange.ItemPositionChange:
            for arista in self.aristas:
                arista.actualizarLinea()
        return super().itemChange(change, value)

    def contextMenuEvent(self, event: QGraphicsSceneContextMenuEvent):
        menu = QMenu()
        accion_renombrar = menu.addAction("Renombrar Nodo")
        accion_eliminar = menu.addAction("Eliminar Nodo")

        accion = menu.exec(event.screenPos())
        if accion == accion_renombrar:
            self.renombrar()
        elif accion == accion_eliminar:
            self.eliminar()


    def renombrar(self):
        nuevoNombre, ok = QInputDialog.getText(None, "Cambiar nombre", "Nuevo nombre del nodo:", text=self.nombre)
        if ok and nuevoNombre.strip():
            self.nombre = nuevoNombre.strip()
            self.texto.setPlainText(self.nombre)

    def resaltar(self, activo=True):
        self.colorBorde = self.colorBordeResaltado if activo else self.colorBordeEstandar
        self.anchoBorde = self.anchoBordeResaltado if activo else self.anchoBordeEstandar
        self.update()  # fuerza repintado

    def resaltarResultado(self):
        self.colorBorde = self.colorBordeEstandar = self.colorBordeResaltado
        self.anchoBorde = self.anchoBordeEstandar = self.anchoBordeResaltado
        self.update()

    def eliminar(self):
        confirmacion = QMessageBox.question(
            None,
            "Confirmar eliminación",
            f"¿Estás seguro de que deseas eliminar el nodo '{self.nombre}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if confirmacion == QMessageBox.StandardButton.Yes:
            for arista in list(self.aristas):  # Eliminar aristas conectadas
                self.scene().removeItem(arista)
            self.scene().removeItem(self)
