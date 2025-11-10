# This Python file uses the following encoding: utf-8
import sys
import mysql.connector
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from ui_formmahasiswa import Ui_Form  # hasil dari pyside6-uic formmahasiswa.ui -o ui_formmahasiswa.py


class Mahasiswa(QWidget):
    def __init__(self):
        super(Mahasiswa, self).__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Koneksi ke database
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",  # ganti jika ada password
                database="pendidikan"
            )
            self.cursor = self.conn.cursor()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", f"Gagal konek ke database!\n{err}")
            sys.exit(1)

        # Tampilkan data ke tabel saat form dibuka
        self.tampil_data()

        # Hubungkan tombol dengan fungsi
        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.tableWidget.cellClicked.connect(self.isi_form_dari_tabel)

    # --- Fungsi menampilkan data dari MySQL ke TableWidget
    def tampil_data(self):
        self.ui.tableWidget.setRowCount(0)
        self.cursor.execute("SELECT * FROM mahasiswa")
        result = self.cursor.fetchall()
        for row_number, row_data in enumerate(result):
            self.ui.tableWidget.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.ui.tableWidget.setItem(row_number, column_number, QTableWidgetItem(str(data)))

    # --- Fungsi menambah data baru
    def tambah_data(self):
        nim = self.ui.nIMLineEdit.text()
        nama = self.ui.namaLineEdit.text()
        alamat = self.ui.alamatLineEdit.text()
        prodi = self.ui.program_studiLineEdit.text()

        if nim == "" or nama == "":
            QMessageBox.warning(self, "Input Error", "NIM dan Nama wajib diisi!")
            return

        try:
            sql = "INSERT INTO mahasiswa (NIM, Nama, Alamat, program_studi) VALUES (%s, %s, %s, %s)"
            self.cursor.execute(sql, (nim, nama, alamat, prodi))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil ditambahkan.")
            self.tampil_data()
            self.kosongkan_form()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", f"Gagal menambah data!\n{err}")

    # --- Fungsi edit data
    def edit_data(self):
        nim = self.ui.nIMLineEdit.text()
        nama = self.ui.namaLineEdit.text()
        alamat = self.ui.alamatLineEdit.text()
        prodi = self.ui.program_studiLineEdit.text()

        if nim == "":
            QMessageBox.warning(self, "Input Error", "Pilih data dari tabel yang ingin diedit!")
            return

        try:
            sql = "UPDATE mahasiswa SET Nama=%s, Alamat=%s, program_studi=%s WHERE NIM=%s"
            self.cursor.execute(sql, (nama, alamat, prodi, nim))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil diupdate.")
            self.tampil_data()
            self.kosongkan_form()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Database Error", f"Gagal mengedit data!\n{err}")

    # --- Fungsi hapus data
    def hapus_data(self):
        nim = self.ui.nIMLineEdit.text()
        if nim == "":
            QMessageBox.warning(self, "Input Error", "Pilih data yang ingin dihapus!")
            return

        confirm = QMessageBox.question(
            self, "Konfirmasi", f"Yakin ingin menghapus data NIM {nim}?",
            QMessageBox.Yes | QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            try:
                sql = "DELETE FROM mahasiswa WHERE NIM=%s"
                self.cursor.execute(sql, (nim,))
                self.conn.commit()
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus.")
                self.tampil_data()
                self.kosongkan_form()
            except mysql.connector.Error as err:
                QMessageBox.critical(self, "Database Error", f"Gagal menghapus data!\n{err}")

    # --- Fungsi isi form saat klik data di tabel
    def isi_form_dari_tabel(self, row):
        self.ui.nIMLineEdit.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.namaLineEdit.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.alamatLineEdit.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.program_studiLineEdit.setText(self.ui.tableWidget.item(row, 3).text())

    # --- Fungsi untuk membersihkan input
    def kosongkan_form(self):
        self.ui.nIMLineEdit.clear()
        self.ui.namaLineEdit.clear()
        self.ui.alamatLineEdit.clear()
        self.ui.program_studiLineEdit.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Mahasiswa()
    window.show()
    sys.exit(app.exec())
