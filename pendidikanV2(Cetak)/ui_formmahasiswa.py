# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formmahasiswa.ui'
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
        Form.resize(851, 504)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 60, 451, 135))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.nIMLabel = QLabel(self.formLayoutWidget)
        self.nIMLabel.setObjectName(u"nIMLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.nIMLabel)

        self.nIMLineEdit = QLineEdit(self.formLayoutWidget)
        self.nIMLineEdit.setObjectName(u"nIMLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.nIMLineEdit)

        self.namaLabel = QLabel(self.formLayoutWidget)
        self.namaLabel.setObjectName(u"namaLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaLabel)

        self.namaLineEdit = QLineEdit(self.formLayoutWidget)
        self.namaLineEdit.setObjectName(u"namaLineEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.namaLineEdit)

        self.alamatLabel = QLabel(self.formLayoutWidget)
        self.alamatLabel.setObjectName(u"alamatLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.alamatLabel)

        self.alamatLineEdit = QLineEdit(self.formLayoutWidget)
        self.alamatLineEdit.setObjectName(u"alamatLineEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.alamatLineEdit)

        self.program_studiLabel = QLabel(self.formLayoutWidget)
        self.program_studiLabel.setObjectName(u"program_studiLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.program_studiLabel)

        self.program_studiLineEdit = QLineEdit(self.formLayoutWidget)
        self.program_studiLineEdit.setObjectName(u"program_studiLineEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.program_studiLineEdit)

        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(70, 230, 90, 29))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(200, 230, 90, 29))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(320, 230, 90, 29))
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
        self.tableWidget.setGeometry(QRect(80, 280, 641, 192))
        self.btnCetakPdf = QPushButton(Form)
        self.btnCetakPdf.setObjectName(u"btnCetakPdf")
        self.btnCetakPdf.setGeometry(QRect(440, 230, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.nIMLabel.setText(QCoreApplication.translate("Form", u"NIM", None))
        self.namaLabel.setText(QCoreApplication.translate("Form", u"Nama", None))
        self.alamatLabel.setText(QCoreApplication.translate("Form", u"Alamat", None))
        self.program_studiLabel.setText(QCoreApplication.translate("Form", u"program_studi", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"TAMBAH", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"NIM", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Alamat", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"program_studi", None));
        self.btnCetakPdf.setText(QCoreApplication.translate("Form", u"CETAK", None))
    # retranslateUi

