# This Python file uses the following encoding: utf-8
import sys
import mysql.connector
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QMessageBox,
    QTableWidgetItem,
    QFileDialog
)
from PySide6.QtGui import QTextDocument
from PySide6.QtPrintSupport import QPrinter
from ui_formmahasiswa import Ui_Form


class Mahasiswa(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="pendidikan"
            )
            self.cursor = self.conn.cursor()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", str(err))
            sys.exit(1)

        self.tampil_data()

        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.btnCetakPdf.clicked.connect(self.cetak_pdf)
        self.ui.tableWidget.cellClicked.connect(self.isi_form_dari_tabel)

    def tampil_data(self):
        self.ui.tableWidget.setRowCount(0)
        self.cursor.execute("SELECT * FROM mahasiswa")
        result = self.cursor.fetchall()

        for row_number, row_data in enumerate(result):
            self.ui.tableWidget.insertRow(row_number)
            for col, data in enumerate(row_data):
                self.ui.tableWidget.setItem(
                    row_number,
                    col,
                    QTableWidgetItem(str(data))
                )

    def tambah_data(self):
        nim = self.ui.nIMLineEdit.text()
        nama = self.ui.namaLineEdit.text()
        alamat = self.ui.alamatLineEdit.text()
        prodi = self.ui.program_studiLineEdit.text()

        if nim == "" or nama == "":
            QMessageBox.warning(self, "Error", "NIM dan Nama wajib diisi")
            return

        try:
            sql = "INSERT INTO mahasiswa (NIM, Nama, Alamat, program_studi) VALUES (%s,%s,%s,%s)"
            self.cursor.execute(sql, (nim, nama, alamat, prodi))
            self.conn.commit()
            self.tampil_data()
            self.kosongkan_form()
            QMessageBox.information(self, "Sukses", "Data berhasil ditambahkan")
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", str(err))

    def edit_data(self):
        nim = self.ui.nIMLineEdit.text()
        if nim == "":
            QMessageBox.warning(self, "Error", "Pilih data dari tabel")
            return

        try:
            sql = "UPDATE mahasiswa SET Nama=%s, Alamat=%s, program_studi=%s WHERE NIM=%s"
            self.cursor.execute(
                sql,
                (
                    self.ui.namaLineEdit.text(),
                    self.ui.alamatLineEdit.text(),
                    self.ui.program_studiLineEdit.text(),
                    nim
                )
            )
            self.conn.commit()
            self.tampil_data()
            self.kosongkan_form()
            QMessageBox.information(self, "Sukses", "Data berhasil diupdate")
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", str(err))

    def hapus_data(self):
        nim = self.ui.nIMLineEdit.text()
        if nim == "":
            QMessageBox.warning(self, "Error", "Pilih data yang ingin dihapus")
            return

        confirm = QMessageBox.question(
            self,
            "Konfirmasi",
            f"Hapus data NIM {nim}",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            try:
                sql = "DELETE FROM mahasiswa WHERE NIM=%s"
                self.cursor.execute(sql, (nim,))
                self.conn.commit()
                self.tampil_data()
                self.kosongkan_form()
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus")
            except mysql.connector.Error as err:
                QMessageBox.critical(self, "Database Error", str(err))

    def isi_form_dari_tabel(self, row):
        self.ui.nIMLineEdit.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.namaLineEdit.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.alamatLineEdit.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.program_studiLineEdit.setText(self.ui.tableWidget.item(row, 3).text())

    def kosongkan_form(self):
        self.ui.nIMLineEdit.clear()
        self.ui.namaLineEdit.clear()
        self.ui.alamatLineEdit.clear()
        self.ui.program_studiLineEdit.clear()

    def cetak_pdf(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan PDF",
            "data_mahasiswa.pdf",
            "PDF Files (*.pdf)"
        )

        if file_path == "":
            return

        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(file_path)

        html = "<h3>Data Mahasiswa</h3>"
        html += "<table border='1' cellspacing='0' cellpadding='4'>"
        html += "<tr><th>NIM</th><th>Nama</th><th>Alamat</th><th>Program Studi</th></tr>"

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


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Mahasiswa()
    window.show()
    sys.exit(app.exec())
