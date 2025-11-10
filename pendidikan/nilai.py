# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import Qt
from ui_formnilai import Ui_Form
import mysql.connector


class Nilai(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Koneksi ke database
        self.koneksi = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="pendidikan"
        )
        self.cursor = self.koneksi.cursor()

        # Tampilkan data saat awal
        self.tampil_data()

        # Hubungkan tombol dengan fungsi
        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.tableWidget.cellClicked.connect(self.isi_form_dari_tabel)

    def tampil_data(self):
        """Menampilkan semua data dari tabel nilai ke QTableWidget"""
        try:
            self.cursor.execute("SELECT * FROM nilai")
            hasil = self.cursor.fetchall()

            self.ui.tableWidget.setRowCount(len(hasil))
            self.ui.tableWidget.setColumnCount(5)
            self.ui.tableWidget.setHorizontalHeaderLabels(
                ["ID_Nilai", "KD_Matakuliah", "NIM", "Nilai_akhir", "Keterangan"]
            )

            for row_index, row_data in enumerate(hasil):
                for col_index, col_data in enumerate(row_data):
                    item = QTableWidgetItem(str(col_data))
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    self.ui.tableWidget.setItem(row_index, col_index, item)

        except Exception as e:
            QMessageBox.warning(self, "Error", f"Gagal menampilkan data: {str(e)}")

    def tambah_data(self):
        """Menambahkan data baru ke tabel nilai"""
        try:
            id_nilai = self.ui.iD_NilaiLineEdit.text()
            kd_mk = self.ui.kD_MatakuliahLineEdit.text()
            nim = self.ui.nIMLineEdit.text()
            nilai = self.ui.nilai_akhirLineEdit.text()
            ket = self.ui.keteranganLineEdit.text()

            if not id_nilai or not kd_mk or not nim:
                QMessageBox.warning(self, "Peringatan", "ID_Nilai, KD_Matakuliah, dan NIM harus diisi!")
                return

            sql = "INSERT INTO nilai (ID_Nilai, KD_Matakuliah, NIM, Nilai_akhir, Keterangan) VALUES (%s, %s, %s, %s, %s)"
            self.cursor.execute(sql, (id_nilai, kd_mk, nim, nilai, ket))
            self.koneksi.commit()

            QMessageBox.information(self, "Sukses", "Data berhasil ditambahkan!")
            self.tampil_data()
            self.bersihkan_form()

        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", f"Gagal menambahkan data: {str(e)}")

    def edit_data(self):
        """Mengedit data berdasarkan ID_Nilai"""
        try:
            id_nilai = self.ui.iD_NilaiLineEdit.text()
            kd_mk = self.ui.kD_MatakuliahLineEdit.text()
            nim = self.ui.nIMLineEdit.text()
            nilai = self.ui.nilai_akhirLineEdit.text()
            ket = self.ui.keteranganLineEdit.text()

            if not id_nilai:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diedit!")
                return

            sql = """UPDATE nilai
                     SET KD_Matakuliah=%s, NIM=%s, Nilai_akhir=%s, Keterangan=%s
                     WHERE ID_Nilai=%s"""
            self.cursor.execute(sql, (kd_mk, nim, nilai, ket, id_nilai))
            self.koneksi.commit()

            QMessageBox.information(self, "Sukses", "Data berhasil diperbarui!")
            self.tampil_data()
            self.bersihkan_form()

        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", f"Gagal mengedit data: {str(e)}")

    def hapus_data(self):
        """Menghapus data berdasarkan ID_Nilai"""
        try:
            id_nilai = self.ui.iD_NilaiLineEdit.text()

            if not id_nilai:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
                return

            konfirmasi = QMessageBox.question(
                self,
                "Konfirmasi",
                f"Yakin ingin menghapus data ID_Nilai {id_nilai}?",
                QMessageBox.Yes | QMessageBox.No
            )

            if konfirmasi == QMessageBox.Yes:
                sql = "DELETE FROM nilai WHERE ID_Nilai=%s"
                self.cursor.execute(sql, (id_nilai,))
                self.koneksi.commit()

                QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
                self.tampil_data()
                self.bersihkan_form()

        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data: {str(e)}")

    def isi_form_dari_tabel(self, row, column):
        """Isi QLineEdit dengan data yang dipilih dari tabel"""
        self.ui.iD_NilaiLineEdit.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.kD_MatakuliahLineEdit.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.nIMLineEdit.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.nilai_akhirLineEdit.setText(self.ui.tableWidget.item(row, 3).text())
        self.ui.keteranganLineEdit.setText(self.ui.tableWidget.item(row, 4).text())

    def bersihkan_form(self):
        """Membersihkan input form"""
        self.ui.iD_NilaiLineEdit.clear()
        self.ui.kD_MatakuliahLineEdit.clear()
        self.ui.nIMLineEdit.clear()
        self.ui.nilai_akhirLineEdit.clear()
        self.ui.keteranganLineEdit.clear()
