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
from ui_formmata_kuliah import Ui_Form


class MataKuliah(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.koneksi_db()
        self.tampil_data()

        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.btnCetakPdf.clicked.connect(self.cetak_pdf)
        self.ui.tableWidget.cellClicked.connect(self.isi_ke_form)

    def koneksi_db(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="pendidikan"
            )
            self.cursor = self.conn.cursor()
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", str(e))

    def tampil_data(self):
        self.ui.tableWidget.setRowCount(0)
        self.cursor.execute("SELECT * FROM mata_kuliah")
        data = self.cursor.fetchall()

        for row, row_data in enumerate(data):
            self.ui.tableWidget.insertRow(row)
            for col, item in enumerate(row_data):
                self.ui.tableWidget.setItem(
                    row,
                    col,
                    QTableWidgetItem(str(item))
                )

    def tambah_data(self):
        kd = self.ui.kD_MatakuliahLineEdit.text()
        nama = self.ui.nama_MatakuliahLineEdit.text()
        sks = self.ui.jumlah_SKSLineEdit.text()
        semester = self.ui.semesterLineEdit.text()

        if kd == "" or nama == "":
            QMessageBox.warning(self, "Error", "Kode dan Nama wajib diisi")
            return

        try:
            sql = """
                INSERT INTO mata_kuliah
                (KD_Matakuliah, Nama_Matakuliah, Jumlah_SKS, semester)
                VALUES (%s, %s, %s, %s)
            """
            self.cursor.execute(sql, (kd, nama, sks, semester))
            self.conn.commit()
            self.tampil_data()
            self.clear_form()
            QMessageBox.information(self, "Sukses", "Data ditambahkan")
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", str(e))

    def edit_data(self):
        kd = self.ui.kD_MatakuliahLineEdit.text()

        if kd == "":
            QMessageBox.warning(self, "Error", "Pilih data dulu")
            return

        try:
            sql = """
                UPDATE mata_kuliah
                SET Nama_Matakuliah=%s,
                    Jumlah_SKS=%s,
                    semester=%s
                WHERE KD_Matakuliah=%s
            """
            self.cursor.execute(
                sql,
                (
                    self.ui.nama_MatakuliahLineEdit.text(),
                    self.ui.jumlah_SKSLineEdit.text(),
                    self.ui.semesterLineEdit.text(),
                    kd
                )
            )
            self.conn.commit()
            self.tampil_data()
            self.clear_form()
            QMessageBox.information(self, "Sukses", "Data diupdate")
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", str(e))

    def hapus_data(self):
        kd = self.ui.kD_MatakuliahLineEdit.text()

        if kd == "":
            QMessageBox.warning(self, "Error", "Pilih data dulu")
            return

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi",
            f"Hapus KD_Matakuliah {kd}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            try:
                sql = "DELETE FROM mata_kuliah WHERE KD_Matakuliah=%s"
                self.cursor.execute(sql, (kd,))
                self.conn.commit()
                self.tampil_data()
                self.clear_form()
                QMessageBox.information(self, "Sukses", "Data dihapus")
            except mysql.connector.Error as e:
                QMessageBox.critical(self, "Error", str(e))

    def isi_ke_form(self, row, column):
        self.ui.kD_MatakuliahLineEdit.setText(
            self.ui.tableWidget.item(row, 0).text()
        )
        self.ui.nama_MatakuliahLineEdit.setText(
            self.ui.tableWidget.item(row, 1).text()
        )
        self.ui.jumlah_SKSLineEdit.setText(
            self.ui.tableWidget.item(row, 2).text()
        )
        self.ui.semesterLineEdit.setText(
            self.ui.tableWidget.item(row, 3).text()
        )

    def clear_form(self):
        self.ui.kD_MatakuliahLineEdit.clear()
        self.ui.nama_MatakuliahLineEdit.clear()
        self.ui.jumlah_SKSLineEdit.clear()
        self.ui.semesterLineEdit.clear()

    def cetak_pdf(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Simpan PDF",
            "data_mata_kuliah.pdf",
            "PDF Files (*.pdf)"
        )

        if file_path == "":
            return

        printer = QPrinter(QPrinter.HighResolution)
        printer.setOutputFormat(QPrinter.PdfFormat)
        printer.setOutputFileName(file_path)

        html = "<h3>Data Mata Kuliah</h3>"
        html += "<table border='1' cellspacing='0' cellpadding='4'>"
        html += "<tr>"
        html += "<th>Kode</th><th>Nama</th><th>SKS</th><th>Semester</th>"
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
