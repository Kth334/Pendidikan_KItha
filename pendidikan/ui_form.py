# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionmahasiswa = QAction(MainWindow)
        self.actionmahasiswa.setObjectName(u"actionmahasiswa")
        self.actiondosen = QAction(MainWindow)
        self.actiondosen.setObjectName(u"actiondosen")
        self.actionnilai_akhir = QAction(MainWindow)
        self.actionnilai_akhir.setObjectName(u"actionnilai_akhir")
        self.actionmata_kuliah = QAction(MainWindow)
        self.actionmata_kuliah.setObjectName(u"actionmata_kuliah")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 25))
        self.menuMenu = QMenu(self.menubar)
        self.menuMenu.setObjectName(u"menuMenu")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuMenu.menuAction())
        self.menuMenu.addAction(self.actionmahasiswa)
        self.menuMenu.addAction(self.actiondosen)
        self.menuMenu.addAction(self.actionnilai_akhir)
        self.menuMenu.addAction(self.actionmata_kuliah)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionmahasiswa.setText(QCoreApplication.translate("MainWindow", u"mahasiswa", None))
        self.actiondosen.setText(QCoreApplication.translate("MainWindow", u"dosen", None))
        self.actionnilai_akhir.setText(QCoreApplication.translate("MainWindow", u"nilai", None))
        self.actionmata_kuliah.setText(QCoreApplication.translate("MainWindow", u"mata_kuliah", None))
        self.menuMenu.setTitle(QCoreApplication.translate("MainWindow", u"Menu", None))
    # retranslateUi

