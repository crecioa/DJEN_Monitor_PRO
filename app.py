import sys

from PySide6.QtWidgets import QApplication

from core.database import criar_tabelas, inserir_tribunais
from interface.main_window import MainWindow


def main():

    criar_tabelas()
    inserir_tribunais()

    app = QApplication(sys.argv)

    janela = MainWindow()
    janela.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()