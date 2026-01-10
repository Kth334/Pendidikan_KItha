# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formnilai.ui'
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
        Form.resize(956, 489)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(110, 20, 481, 170))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iD_NilaiLabel = QLabel(self.formLayoutWidget)
        self.iD_NilaiLabel.setObjectName(u"iD_NilaiLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iD_NilaiLabel)

        self.iD_NilaiLineEdit = QLineEdit(self.formLayoutWidget)
        self.iD_NilaiLineEdit.setObjectName(u"iD_NilaiLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.iD_NilaiLineEdit)

        self.kD_MatakuliahLabel = QLabel(self.formLayoutWidget)
        self.kD_MatakuliahLabel.setObjectName(u"kD_MatakuliahLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.kD_MatakuliahLabel)

        self.kD_MatakuliahLineEdit = QLineEdit(self.formLayoutWidget)
        self.kD_MatakuliahLineEdit.setObjectName(u"kD_MatakuliahLineEdit")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.kD_MatakuliahLineEdit)

        self.nIMLabel = QLabel(self.formLayoutWidget)
        self.nIMLabel.setObjectName(u"nIMLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.nIMLabel)

        self.nIMLineEdit = QLineEdit(self.formLayoutWidget)
        self.nIMLineEdit.setObjectName(u"nIMLineEdit")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.nIMLineEdit)

        self.nilai_akhirLabel = QLabel(self.formLayoutWidget)
        self.nilai_akhirLabel.setObjectName(u"nilai_akhirLabel")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.nilai_akhirLabel)

        self.nilai_akhirLineEdit = QLineEdit(self.formLayoutWidget)
        self.nilai_akhirLineEdit.setObjectName(u"nilai_akhirLineEdit")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.nilai_akhirLineEdit)

        self.keteranganLabel = QLabel(self.formLayoutWidget)
        self.keteranganLabel.setObjectName(u"keteranganLabel")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.keteranganLabel)

        self.keteranganLineEdit = QLineEdit(self.formLayoutWidget)
        self.keteranganLineEdit.setObjectName(u"keteranganLineEdit")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.keteranganLineEdit)

        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(120, 240, 90, 29))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(260, 240, 90, 29))
        self.btnEdit = QPushButton(Form)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(410, 240, 90, 29))
        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 5):
            self.tableWidget.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(60, 280, 681, 192))
        self.btnCetakPdf = QPushButton(Form)
        self.btnCetakPdf.setObjectName(u"btnCetakPdf")
        self.btnCetakPdf.setGeometry(QRect(520, 240, 90, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.iD_NilaiLabel.setText(QCoreApplication.translate("Form", u"ID_Nilai", None))
        self.kD_MatakuliahLabel.setText(QCoreApplication.translate("Form", u"KD_Matakuliah", None))
        self.nIMLabel.setText(QCoreApplication.translate("Form", u"NIM", None))
        self.nilai_akhirLabel.setText(QCoreApplication.translate("Form", u"Nilai_akhir", None))
        self.keteranganLabel.setText(QCoreApplication.translate("Form", u"Keterangan", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"TAMBAH", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID_Nilai", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"KD_Matakuliah", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"NIM", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Nilai_akhir", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Keterangan", None));
        self.btnCetakPdf.setText(QCoreApplication.translate("Form", u"CETAK", None))
    # retranslateUi

