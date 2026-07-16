from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QLabel,
    QMainWindow,
    QMenu,
    QMenuBar,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("DJEN Monitor PRO")
        self.resize(1400, 800)

        self._criar_menu()
        self._criar_centro()
        self.statusBar().showMessage("Sistema iniciado com sucesso.")

    def _criar_menu(self):

        barra = self.menuBar()

        menu_arquivo = barra.addMenu("Arquivo")
        menu_cadastros = barra.addMenu("Cadastros")
        menu_consultas = barra.addMenu("Consultas")
        menu_relatorios = barra.addMenu("Relatórios")
        menu_ferramentas = barra.addMenu("Ferramentas")
        menu_ajuda = barra.addMenu("Ajuda")

        menu_arquivo.addAction(QAction("Sair", self, triggered=self.close))

    def _criar_centro(self):

        texto = QLabel(
            "DJEN Monitor PRO\n\nSistema de Monitoramento Jurídico"
        )

        texto.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.setCentralWidget(texto)