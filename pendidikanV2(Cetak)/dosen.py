# This Python file uses the following encoding: utf-8
import mysql.connector
from PySide6.QtWidgets import (
    QWidget,
    QMessageBox,
    QTableWidgetItem,
    QFileDialog
)
from PySide6.QtGui import QTextDocument
from PySide6.QtPrintSupport import QPrinter
from PySide6.QtCore import Qt
from ui_formdosen import Ui_Form


class Dosen(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.koneksi = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='pendidikan'
        )
        self.cursor = self.koneksi.cursor()

        self.tampil_data()

        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.btnCetakPdf.clicked.connect(self.cetak_pdf)

    def tampil_data(self):
        self.ui.tableWidget.setRowCount(0)
        self.cursor.execute("SELECT * FROM dosen")
        for row_num, row_data in enumerate(self.cursor.fetchall()):
            self.ui.tableWidget.insertRow(row_num)
            for col_num, data in enumerate(row_data):
                item = QTableWidgetItem(str(data))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.ui.tableWidget.setItem(row_num, col_num, item)

    def tambah_data(self):
        nidn = self.ui.nIDNLineEdit.text()
        nama = self.ui.nama_DosenLineEdit.text()
        departemen = self.ui.departemenLineEdit.text()

        if nidn == "" or nama == "":
            QMessageBox.warning(self, "Error", "NIDN dan Nama wajib diisi")
            return

        try:
            sql = "INSERT INTO dosen (NIDN, Nama_Dosen, Departemen) VALUES (%s,%s,%s)"
            self.cursor.execute(sql, (nidn, nama, departemen))
            self.koneksi.commit()
            self.tampil_data()
            self.clear_input()
            QMessageBox.information(self, "Sukses", "Data berhasil ditambahkan")
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Error", str(err))

    def edit_data(self):
        nidn = self.ui.nIDNLineEdit.text()
        nama = self.ui.nama_DosenLineEdit.text()
        departemen = self.ui.departemenLineEdit.text()

        if nidn == "":
            QMessageBox.warning(self, "Error", "Masukkan NIDN")
            return

        try:
            sql = "UPDATE dosen SET Nama_Dosen=%s, Departemen=%s WHERE NIDN=%s"
            self.cursor.execute(sql, (nama, departemen, nidn))
            self.koneksi.commit()
            self.tampil_data()
            self.clear_input()
            QMessageBox.information(self, "Sukses", "Data berhasil diubah")
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Error", str(err))

    def hapus_data(self):
        nidn = self.ui.nIDNLineEdit.text()

        if nidn == "":
            QMessageBox.warning(self, "Error", "Masukkan NIDN")
            return

        confirm = QMessageBox.question(
            self,
            "Konfirmasi",
            f"Hapus data dosen dengan NIDN {nidn}",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            try:
                sql = "DELETE FROM dosen WHERE NIDN=%s"
                self.cursor.execute(sql, (nidn,))
                self.koneksi.commit()
                self.tampil_data()
                self.clear_input()
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus")
            except mysql.connector.Error as err:
                QMessageBox.critical(self, "Error", str(err))

    def clear_input(self):
        self.ui.nIDNLineEdit.clear()
        self.ui.nama_DosenLineEdit.clear()
        self.ui.departemenLineEdit.clear()

    def cetak_pdf(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan PDF",
            "data_dosen.pdf",
            "PDF Files (*.pdf)"
        )

        if file_path == "":
            return

        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(file_path)

        html = "<h3>Data Dosen</h3>"
        html += "<table border='1' cellspacing='0' cellpadding='4'>"
        html += "<tr><th>NIDN</th><th>Nama Dosen</th><th>Departemen</th></tr>"

        for row in range(self.ui.tableWidget.rowCount()):
            html += "<tr>"
            for col in range(self.ui.tableWidget.columnCount()):
                item = self.ui.tableWidget.item(row, col)
                html += f"<td>{item.text() if item else ''}</td>"
            html += "</tr>"

        html += "</table>"

        doc = QTextDocument()
        doc.setHtml(html)
        doc.print_(printer)

        QMessageBox.information(self, "Sukses", "PDF berhasil dibuat")
