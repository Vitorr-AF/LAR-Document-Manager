# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'aluguel1.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(500, 541)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setMinimumSize(QSize(500, 541))
        MainWindow.setMaximumSize(QSize(500, 541))
        MainWindow.setAutoFillBackground(False)
        MainWindow.setStyleSheet(u"QWidget#centralwidget {\n"
"                background-color: #f7f7f7; \n"
"            }\n"
"\n"
"            QPushButton {\n"
"                background-color: #9b59b6;  \n"
"                color: white;\n"
"                border-radius: 5px;\n"
"            }\n"
"\n"
"            QPushButton:hover {\n"
"                background-color: #7d3c98;\n"
"            }")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        sizePolicy.setHeightForWidth(self.centralwidget.sizePolicy().hasHeightForWidth())
        self.centralwidget.setSizePolicy(sizePolicy)
        self.centralwidget.setMinimumSize(QSize(500, 541))
        self.centralwidget.setMaximumSize(QSize(500, 541))
        self.btnCadastrarCliente = QPushButton(self.centralwidget)
        self.btnCadastrarCliente.setObjectName(u"btnCadastrarCliente")
        self.btnCadastrarCliente.setGeometry(QRect(80, 400, 111, 41))
        self.btnCadastrarUsuario = QPushButton(self.centralwidget)
        self.btnCadastrarUsuario.setObjectName(u"btnCadastrarUsuario")
        self.btnCadastrarUsuario.setGeometry(QRect(300, 400, 111, 41))
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 40, 381, 311))
        self.label.setPixmap(QPixmap(u":/images/logo.png"))
        self.label.setScaledContents(True)
        MainWindow.setCentralWidget(self.centralwidget)
        self.btnCadastrarUsuario.raise_()
        self.btnCadastrarCliente.raise_()
        self.label.raise_()
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 500, 21))
        MainWindow.setMenuBar(self.menubar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btnCadastrarCliente.setText(QCoreApplication.translate("MainWindow", u"Cadastrar Cliente", None))
        self.btnCadastrarUsuario.setText(QCoreApplication.translate("MainWindow", u"Cadastrar Usu\u00e1rio", None))
        self.label.setText("")
    # retranslateUi

