from Vistas.VistaTipologia import Ui_FormTopologia
from PyQt6 import QtCore, QtWidgets
from Modelos.CargadorCSV import CargadorCSV
import networkx as nx
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar
from Vistas.VentanaIngresoTabla import Ui_FormIngresoTabla
from Controladores.ControladorIngresoTabla import ventanaIngresoTabla

class ventanaTopologia(QtWidgets.QMainWindow,Ui_FormTopologia):
    def __init__(self,modelo,parent=None):
        super(ventanaTopologia,self).__init__(parent)
        self.setupUi(self)
        self.modelo = modelo
        self.btnCargarTabla.clicked.connect(self.cargar_y_mostrar)
        self.btnAgregarTabla.clicked.connect(self.abrir_ventana_ingreso_tabla)

    def abrir_ventana_ingreso_tabla(self):
        dialogo = ventanaIngresoTabla(self.modelo, self)
        if dialogo.exec():
            self.limpiar_grafico()
            self.mostrar_topologia()

    def cargar_y_mostrar(self):
        exito = CargadorCSV.cargarCSV(
            self,
            self.modelo.conectar_routers,
            self.modelo.limpiar_red  # debe existir en tu modelo
        )
        if exito:
            self.limpiar_grafico()
            self.mostrar_topologia()

    def cargar_datos_prueba(self):
        self.modelo.conectar_routers('A', 'B', 4)
        self.modelo.conectar_routers('A', 'E', 5)
        self.modelo.conectar_routers('B', 'C', 2)
        self.modelo.conectar_routers('B', 'F', 6)
        self.modelo.conectar_routers('C', 'D', 3)
        self.modelo.conectar_routers('C', 'E', 1)
        self.modelo.conectar_routers('D', 'F', 7)
        self.modelo.conectar_routers('E', 'F', 8)

    def limpiar_grafico(self):
        while self.verticalLayout.count():
            item = self.verticalLayout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)

    def mostrar_topologia(self):
        G = self.modelo.construir_grafo_networkx()
        pos = nx.spring_layout(G, seed=42)

        # Crear figura matplotlib
        fig = Figure(figsize=(10, 6))
        ax = fig.add_subplot(111)

        nx.draw(G, pos, with_labels=True, ax=ax, node_size=1200, node_color='lightblue', font_size=14)
        etiquetas = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=etiquetas, ax=ax)

        # Limpiar canvas anterior si existe
        if hasattr(self, 'canvas'):
            self.verticalLayout.itemAt(0).widget().setParent(None)

        # Crear nuevo canvas con la figura
        canvas = FigureCanvas(fig)
        toolbar = NavigationToolbar(canvas, self.frameGraficoTopologia)

        self.verticalLayout.addWidget(toolbar)
        self.verticalLayout.addWidget(canvas)