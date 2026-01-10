# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formdosen.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(908, 515)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(0, 0, 421, 100))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.nIDNLabel = QLabel(self.formLayoutWidget)
        self.nIDNLabel.setObjectName(u"nIDNLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.nIDNLabel)

        self.nIDNLineEdit = QLineEdit(self.formLayoutWidget)
        self.nIDNLineEdit.setObjectName(u"nIDNLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.nIDNLineEdit)

        self.nama_DosenLabel = QLabel(self.formLayoutWidget)
        self.nama_DosenLabel.setObjectName(u"nama_DosenLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.nama_DosenLabel)

        self.nama_DosenLineEdit = QLineEdit(self.formLayoutWidget)
        self.nama_DosenLineEdit.setObjectName(u"nama_DosenLineEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.nama_DosenLineEdit)

        self.departemenLabel = QLabel(self.formLayoutWidget)
        self.departemenLabel.setObjectName(u"departemenLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.departemenLabel)

        self.departemenLineEdit = QLineEdit(self.formLayoutWidget)
        self.departemenLineEdit.setObjectName(u"departemenLineEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.departemenLineEdit)

        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(10, 140, 90, 29))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(120, 140, 90, 29))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(230, 140, 90, 29))
        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 3):
            self.tableWidget.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(20, 230, 501, 192))
        self.btnCetakPdf = QPushButton(Form)
        self.btnCetakPdf.setObjectName(u"btnCetakPdf")
        self.btnCetakPdf.setGeometry(QRect(330, 140, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.nIDNLabel.setText(QCoreApplication.translate("Form", u"NIDN", None))
        self.nama_DosenLabel.setText(QCoreApplication.translate("Form", u"Nama_Dosen", None))
        self.departemenLabel.setText(QCoreApplication.translate("Form", u"Departemen", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"TAMBAH", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"NIDN", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama_Dosen", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Departemen", None));
        self.btnCetakPdf.setText(QCoreApplication.translate("Form", u"CETAK", None))
    # retranslateUi

