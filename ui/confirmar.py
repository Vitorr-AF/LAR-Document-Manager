# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'confirmar.ui'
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
        Form.resize(387, 293)
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(110, 110, 171, 21))
        self.txtSenhaConfirma = QLineEdit(Form)
        self.txtSenhaConfirma.setObjectName(u"txtSenhaConfirma")
        self.txtSenhaConfirma.setGeometry(QRect(130, 130, 113, 20))
        self.btnConfirma = QPushButton(Form)
        self.btnConfirma.setObjectName(u"btnConfirma")
        self.btnConfirma.setGeometry(QRect(150, 240, 75, 23))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"Confirme com a senha atual:", None))
        self.btnConfirma.setText(QCoreApplication.translate("Form", u"Confirmar", None))
    # retranslateUi

