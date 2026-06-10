import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTranslator, QLocale
from .ui.main_window import MainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Network Vision")
    app.setOrganizationName("Network Vision")
    app.setApplicationDisplayName("Network Vision")

    translator = QTranslator()
    locale = QLocale.system().name()
    if translator.load(locale, "./src/network_vision/resources/translations"):
        app.installTranslator(translator)

    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())