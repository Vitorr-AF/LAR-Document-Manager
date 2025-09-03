# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'aluguel3.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.setEnabled(True)
        Form.resize(801, 573)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Form.sizePolicy().hasHeightForWidth())
        Form.setSizePolicy(sizePolicy)
        Form.setMinimumSize(QSize(801, 573))
        Form.setMaximumSize(QSize(801, 573))
        Form.setInputMethodHints(Qt.ImhNone)
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(10, 0, 261, 41))
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(10, 50, 101, 16))
        self.txtNomeLocador = QLineEdit(Form)
        self.txtNomeLocador.setObjectName(u"txtNomeLocador")
        self.txtNomeLocador.setGeometry(QRect(120, 50, 241, 20))
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(10, 80, 47, 13))
        self.txtCPFLocador = QLineEdit(Form)
        self.txtCPFLocador.setObjectName(u"txtCPFLocador")
        self.txtCPFLocador.setGeometry(QRect(120, 80, 131, 20))
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(10, 110, 47, 13))
        self.txtRGLocador = QLineEdit(Form)
        self.txtRGLocador.setObjectName(u"txtRGLocador")
        self.txtRGLocador.setGeometry(QRect(120, 110, 131, 20))
        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(380, 50, 121, 16))
        self.txtEndLocador = QLineEdit(Form)
        self.txtEndLocador.setObjectName(u"txtEndLocador")
        self.txtEndLocador.setGeometry(QRect(520, 50, 241, 20))
        self.label_6 = QLabel(Form)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(550, 110, 91, 16))
        self.label_8 = QLabel(Form)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(270, 80, 141, 16))
        self.txtRepresentadoLocador = QLineEdit(Form)
        self.txtRepresentadoLocador.setObjectName(u"txtRepresentadoLocador")
        self.txtRepresentadoLocador.setGeometry(QRect(420, 80, 241, 20))
        self.txtEstadoLocador = QLineEdit(Form)
        self.txtEstadoLocador.setObjectName(u"txtEstadoLocador")
        self.txtEstadoLocador.setGeometry(QRect(650, 110, 113, 20))
        self.btnVoltarLocador = QPushButton(Form)
        self.btnVoltarLocador.setObjectName(u"btnVoltarLocador")
        self.btnVoltarLocador.setGeometry(QRect(20, 510, 91, 31))
        self.label_9 = QLabel(Form)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(270, 110, 61, 16))
        self.txtPixLocador = QLineEdit(Form)
        self.txtPixLocador.setObjectName(u"txtPixLocador")
        self.txtPixLocador.setGeometry(QRect(370, 110, 113, 20))
        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(660, 500, 101, 41))
        self.txtSenhaNova = QLineEdit(Form)
        self.txtSenhaNova.setObjectName(u"txtSenhaNova")
        self.txtSenhaNova.setGeometry(QRect(100, 200, 113, 20))
        self.txtSenhaNova.setInputMethodHints(Qt.ImhNone)
        self.label_11 = QLabel(Form)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(10, 200, 81, 16))
        self.label_10 = QLabel(Form)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(10, 150, 261, 41))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"<html><head/><body><p><span style=\" font-size:14pt; font-weight:600; font-style:italic;\">Informa\u00e7\u00f5es do Locador:</span></p></body></html>", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Nome Completo:", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"CPF:", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"RG:", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Endere\u00e7o Completo:", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Estado Civ\u00edl:", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Nome do Representado:", None))
        self.btnVoltarLocador.setText(QCoreApplication.translate("Form", u"Voltar", None))
        self.label_9.setText(QCoreApplication.translate("Form", u"Chave Pix:", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"Salvar", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"Nova Senha:", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"<html><head/><body><p><span style=\" font-size:14pt; font-weight:600; font-style:italic;\">Mudan\u00e7a de Senha:</span></p></body></html>", None))
    # retranslateUi

