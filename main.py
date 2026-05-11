from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *
from view import Ui_NameFormatter
from controller import Controller
from model import Model

app = QApplication()
window = Ui_NameFormatter()
window.show()
controller = Controller(window.model, window)
app.exec()