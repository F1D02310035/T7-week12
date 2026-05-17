# Nama  : Alysa Meliana
# NIM   : F1D02310035
# Kelas : Informatika-D


import sys
from PySide6.QtWidgets import QApplication
from dashboard_window import DashboardWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = DashboardWindow()
    window.show()
    sys.exit(app.exec())