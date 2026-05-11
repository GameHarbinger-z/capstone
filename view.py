from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *
from model import Model
from controller import Controller


class Ui_NameFormatter(QMainWindow):
    def __init__(self):
        super().__init__()
        self.centralwidget = QWidget(self)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setAutoFillBackground(False)
        self.centralwidget.setStyleSheet(u"background-color: rgb(255, 170, 255);")
        
        self.stringInput = QLineEdit(self.centralwidget)
        self.stringInput.setObjectName(u"lineEdit")
        self.stringInput.setGeometry(QRect(90, 90, 581, 61))
        self.stringInput.setBaseSize(QSize(0, 0))
        
        self.model = Model(self.stringInput.text)
        self.controller = Controller(self.model, self)
        self.lblTitle = QLabel(self.centralwidget)
        self.lblTitle.setObjectName(u"lblTitle")
        self.lblTitle.setGeometry(QRect(150, 10, 491, 41))
        self.lblTitle.setStyleSheet(u"font: 24pt \"MS Shell Dlg 2\";")
        self.lblTitle.setScaledContents(False)
        self.lblTitle.setAlignment(Qt.AlignCenter)
        
        self.capitalizeBtn = QPushButton(self.centralwidget)
        self.capitalizeBtn.setObjectName(u"capitalizeBtn")
        self.capitalizeBtn.setGeometry(QRect(150, 350, 161, 31))
        self.capitalizeBtn.clicked.connect(self.controller.capitalize)
        
        self.inverBtn = QPushButton(self.centralwidget)
        self.inverBtn.setObjectName(u"inverBtn")
        self.inverBtn.setGeometry(QRect(430, 350, 161, 31))
        self.inverBtn.clicked.connect(self.controller.invert)

        
        self.clearBtn = QPushButton(self.centralwidget)
        self.clearBtn.setObjectName(u"clearBtn")
        self.clearBtn.setGeometry(QRect(240, 470, 91, 31))
        self.capitalizeBtn.clicked.connect(self.controller.clear)

        
        self.exitBtn = QPushButton(self.centralwidget)
        self.exitBtn.setObjectName(u"exitBtn")
        self.exitBtn.setGeometry(QRect(400, 470, 91, 31))
        self.exitBtn.clicked.connect(QApplication.instance().quit)
        
        
        
        #self.stringInput.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        
        self.lblOutput = QLabel(self.centralwidget)
        self.lblOutput.setObjectName(u"lblOutput")
        self.lblOutput.setGeometry(QRect(90, 190, 581, 63))
        
        #self.lblOutput.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(self)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 21))
        self.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(self)
        self.statusbar.setObjectName(u"statusbar")
        self.setStatusBar(self.statusbar)
        
        

        self.retranslateUi()

        QMetaObject.connectSlotsByName(self)
    # setupUi

    def retranslateUi(self):
        self.setWindowTitle(QCoreApplication.translate("NameFormatter", u"MainWindow", None))
        self.lblTitle.setText(QCoreApplication.translate("NameFormatter", u"Name Formatter", None))
        self.capitalizeBtn.setText(QCoreApplication.translate("NameFormatter", u"Capitalize", None))
        self.inverBtn.setText(QCoreApplication.translate("NameFormatter", u"Invert", None))
        self.clearBtn.setText(QCoreApplication.translate("NameFormatter", u"Clear", None))
        self.exitBtn.setText(QCoreApplication.translate("NameFormatter", u"Exit", None))
        self.stringInput.setText(QCoreApplication.translate("NameFormatter", u"Enter Your text here", None))
        self.lblOutput.setText("")
    # retranslateUi
