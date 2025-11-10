# This Python file uses the following encoding: utf-8
import mysql.connector
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from ui_dosen import Ui_Form  # karena class-nya bernama Ui_Form
from PySide6.QtCore import Qt

class Dosen(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Koneksi ke database MySQL
        self.koneksi = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='pendidikan'
        )
        self.cursor = self.koneksi.cursor()

        # Tampilkan data dosen saat pertama kali dibuka
        self.tampil_data()

        # Hubungkan tombol ke fungsi
        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)

    def tampil_data(self):
        """Menampilkan semua data dosen ke tabel."""
        self.ui.tableWidget.setRowCount(0)
        self.cursor.execute("SELECT * FROM dosen")
        for row_num, row_data in enumerate(self.cursor.fetchall()):
            self.ui.tableWidget.insertRow(row_num)
            for col_num, data in enumerate(row_data):
                item = QTableWidgetItem(str(data))
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)  # Non-editable
                self.ui.tableWidget.setItem(row_num, col_num, item)

    def tambah_data(self):
        """Menambahkan data dosen ke database."""
        nidn = self.ui.nIDNLineEdit.text()
        nama = self.ui.nama_DosenLineEdit.text()
        departemen = self.ui.departemenLineEdit.text()

        if not nidn or not nama:
            QMessageBox.warning(self, "Peringatan", "NIDN dan Nama wajib diisi!")
            return

        try:
            sql = "INSERT INTO dosen (NIDN, Nama_Dosen, Departemen) VALUES (%s, %s, %s)"
            self.cursor.execute(sql, (nidn, nama, departemen))
            self.koneksi.commit()
            QMessageBox.information(self, "Sukses", "Data dosen berhasil ditambahkan!")
            self.tampil_data()
            self.clear_input()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Error", f"Gagal menambah data: {err}")

    def edit_data(self):
        """Mengedit data dosen berdasarkan NIDN."""
        nidn = self.ui.nIDNLineEdit.text()
        nama = self.ui.nama_DosenLineEdit.text()
        departemen = self.ui.departemenLineEdit.text()

        if not nidn:
            QMessageBox.warning(self, "Peringatan", "Masukkan NIDN untuk mengedit data!")
            return

        try:
            sql = "UPDATE dosen SET Nama_Dosen=%s, Departemen=%s WHERE NIDN=%s"
            self.cursor.execute(sql, (nama, departemen, nidn))
            self.koneksi.commit()
            QMessageBox.information(self, "Sukses", "Data dosen berhasil diperbarui!")
            self.tampil_data()
            self.clear_input()
        except mysql.connector.Error as err:
            QMessageBox.critical(self, "Error", f"Gagal mengedit data: {err}")

    def hapus_data(self):
        """Menghapus data dosen berdasarkan NIDN."""
        nidn = self.ui.nIDNLineEdit.text()

        if not nidn:
            QMessageBox.warning(self, "Peringatan", "Masukkan NIDN untuk menghapus data!")
            return

        confirm = QMessageBox.question(
            self, "Konfirmasi", f"Yakin ingin menghapus dosen dengan NIDN {nidn}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            try:
                sql = "DELETE FROM dosen WHERE NIDN=%s"
                self.cursor.execute(sql, (nidn,))
                self.koneksi.commit()
                QMessageBox.information(self, "Sukses", "Data dosen berhasil dihapus!")
                self.tampil_data()
                self.clear_input()
            except mysql.connector.Error as err:
                QMessageBox.critical(self, "Error", f"Gagal menghapus data: {err}")

    def clear_input(self):
        """Mengosongkan input."""
        self.ui.nIDNLineEdit.clear()
        self.ui.nama_DosenLineEdit.clear()
        self.ui.departemenLineEdit.clear()
