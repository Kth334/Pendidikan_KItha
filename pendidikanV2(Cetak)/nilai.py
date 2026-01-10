# This Python file uses the following encoding: utf-8
import mysql.connector
from PySide6.QtWidgets import (
    QWidget,
    QTableWidgetItem,
    QMessageBox,
    QFileDialog
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QTextDocument
from PySide6.QtPrintSupport import QPrinter
from ui_formnilai import Ui_Form


class Nilai(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.koneksi = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="pendidikan"
        )
        self.cursor = self.koneksi.cursor()

        self.tampil_data()

        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.btnCetakPdf.clicked.connect(self.cetak_pdf)
        self.ui.tableWidget.cellClicked.connect(self.isi_form_dari_tabel)

    def tampil_data(self):
        self.cursor.execute("SELECT * FROM nilai")
        data = self.cursor.fetchall()

        self.ui.tableWidget.setRowCount(0)
        self.ui.tableWidget.setColumnCount(5)
        self.ui.tableWidget.setHorizontalHeaderLabels(
            ["ID_Nilai", "KD_Matakuliah", "NIM", "Nilai_akhir", "Keterangan"]
        )

        for row, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row)
            for col, item in enumerate(row_data):
                table_item = QTableWidgetItem(str(item))
                table_item.setFlags(table_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.ui.tableWidget.setItem(row, col, table_item)

    def tambah_data(self):
        id_nilai = self.ui.iD_NilaiLineEdit.text()
        kd_mk = self.ui.kD_MatakuliahLineEdit.text()
        nim = self.ui.nIMLineEdit.text()
        nilai = self.ui.nilai_akhirLineEdit.text()
        ket = self.ui.keteranganLineEdit.text()

        if id_nilai == "" or kd_mk == "" or nim == "":
            QMessageBox.warning(self, "Error", "ID, Kode, dan NIM wajib diisi")
            return

        try:
            sql = """
                INSERT INTO nilai
                (ID_Nilai, KD_Matakuliah, NIM, Nilai_akhir, Keterangan)
                VALUES (%s, %s, %s, %s, %s)
            """
            self.cursor.execute(sql, (id_nilai, kd_mk, nim, nilai, ket))
            self.koneksi.commit()
            self.tampil_data()
            self.bersihkan_form()
            QMessageBox.information(self, "Sukses", "Data ditambahkan")
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", str(e))

    def edit_data(self):
        id_nilai = self.ui.iD_NilaiLineEdit.text()

        if id_nilai == "":
            QMessageBox.warning(self, "Error", "Pilih data dulu")
            return

        try:
            sql = """
                UPDATE nilai
                SET KD_Matakuliah=%s,
                    NIM=%s,
                    Nilai_akhir=%s,
                    Keterangan=%s
                WHERE ID_Nilai=%s
            """
            self.cursor.execute(
                sql,
                (
                    self.ui.kD_MatakuliahLineEdit.text(),
                    self.ui.nIMLineEdit.text(),
                    self.ui.nilai_akhirLineEdit.text(),
                    self.ui.keteranganLineEdit.text(),
                    id_nilai
                )
            )
            self.koneksi.commit()
            self.tampil_data()
            self.bersihkan_form()
            QMessageBox.information(self, "Sukses", "Data diupdate")
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", str(e))

    def hapus_data(self):
        id_nilai = self.ui.iD_NilaiLineEdit.text()

        if id_nilai == "":
            QMessageBox.warning(self, "Error", "Pilih data dulu")
            return

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi",
            f"Hapus ID_Nilai {id_nilai}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            try:
                sql = "DELETE FROM nilai WHERE ID_Nilai=%s"
                self.cursor.execute(sql, (id_nilai,))
                self.koneksi.commit()
                self.tampil_data()
                self.bersihkan_form()
                QMessageBox.information(self, "Sukses", "Data dihapus")
            except mysql.connector.Error as e:
                QMessageBox.critical(self, "Error", str(e))

    def isi_form_dari_tabel(self, row, column):
        self.ui.iD_NilaiLineEdit.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.kD_MatakuliahLineEdit.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.nIMLineEdit.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.nilai_akhirLineEdit.setText(self.ui.tableWidget.item(row, 3).text())
        self.ui.keteranganLineEdit.setText(self.ui.tableWidget.item(row, 4).text())

    def bersihkan_form(self):
        self.ui.iD_NilaiLineEdit.clear()
        self.ui.kD_MatakuliahLineEdit.clear()
        self.ui.nIMLineEdit.clear()
        self.ui.nilai_akhirLineEdit.clear()
        self.ui.keteranganLineEdit.clear()

    def cetak_pdf(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan PDF",
            "data_nilai.pdf",
            "PDF Files (*.pdf)"
        )

        if file_path == "":
            return

        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(file_path)

        html = "<h3>Data Nilai Mahasiswa</h3>"
        html += "<table border='1' cellspacing='0' cellpadding='4'>"
        html += "<tr>"
        html += "<th>ID Nilai</th><th>Kode MK</th><th>NIM</th><th>Nilai</th><th>Keterangan</th>"
        html += "</tr>"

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
