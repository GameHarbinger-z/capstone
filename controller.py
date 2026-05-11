from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *

class Controller():
    def __init__(self, model, view):
        self.model = model
        self.view = view
                
    def capitalize(self):
        self.view.lblOutput = self.model.capitalize
    
    def invert(self):
        self.view.lblOutput = self.model.invert
    
    def clear(self):
        self.view.stringInput = self.model.clear
    
    def exit(self):
        QApplication.instance().quit