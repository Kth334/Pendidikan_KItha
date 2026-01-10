# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formmata_kuliah.ui'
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
        Form.resize(938, 501)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(10, 10, 461, 135))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.kD_MatakuliahLabel = QLabel(self.formLayoutWidget)
        self.kD_MatakuliahLabel.setObjectName(u"kD_MatakuliahLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.kD_MatakuliahLabel)

        self.kD_MatakuliahLineEdit = QLineEdit(self.formLayoutWidget)
        self.kD_MatakuliahLineEdit.setObjectName(u"kD_MatakuliahLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.kD_MatakuliahLineEdit)

        self.nama_MatakuliahLabel = QLabel(self.formLayoutWidget)
        self.nama_MatakuliahLabel.setObjectName(u"nama_MatakuliahLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.nama_MatakuliahLabel)

        self.nama_MatakuliahLineEdit = QLineEdit(self.formLayoutWidget)
        self.nama_MatakuliahLineEdit.setObjectName(u"nama_MatakuliahLineEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.nama_MatakuliahLineEdit)

        self.jumlah_SKSLabel = QLabel(self.formLayoutWidget)
        self.jumlah_SKSLabel.setObjectName(u"jumlah_SKSLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.jumlah_SKSLabel)

        self.jumlah_SKSLineEdit = QLineEdit(self.formLayoutWidget)
        self.jumlah_SKSLineEdit.setObjectName(u"jumlah_SKSLineEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.jumlah_SKSLineEdit)

        self.semesterLabel = QLabel(self.formLayoutWidget)
        self.semesterLabel.setObjectName(u"semesterLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.semesterLabel)

        self.semesterLineEdit = QLineEdit(self.formLayoutWidget)
        self.semesterLineEdit.setObjectName(u"semesterLineEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.semesterLineEdit)

        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(40, 170, 90, 29))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(140, 200, 90, 29))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(40, 200, 90, 29))
        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 4):
            self.tableWidget.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(20, 260, 701, 192))
        self.btnCetakPdf = QPushButton(Form)
        self.btnCetakPdf.setObjectName(u"btnCetakPdf")
        self.btnCetakPdf.setGeometry(QRect(140, 170, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.kD_MatakuliahLabel.setText(QCoreApplication.translate("Form", u"KD_Matakuliah", None))
        self.nama_MatakuliahLabel.setText(QCoreApplication.translate("Form", u"Nama_Matakuliah", None))
        self.jumlah_SKSLabel.setText(QCoreApplication.translate("Form", u"Jumlah_SKS", None))
        self.semesterLabel.setText(QCoreApplication.translate("Form", u"semester", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"TAMBAH", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"KD_Matakuliah", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama_Matakuliah", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Jumlah_SKS", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"semester", None));
        self.btnCetakPdf.setText(QCoreApplication.translate("Form", u"CETAK", None))
    # retranslateUi

