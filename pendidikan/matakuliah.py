# This Python file uses the following encoding: utf-8
import mysql.connector
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from ui_mata_kuliah import Ui_Form


class MataKuliah(QWidget):
    def __init__(self):
        super(MataKuliah, self).__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.koneksi_db()
        self.tampil_data()

        # Hubungkan tombol ke fungsi
        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnEdit.clicked.connect(self.edit_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.tableWidget.cellClicked.connect(self.isi_ke_form)

    # ==================== KONEKSI DATABASE ====================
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
            QMessageBox.critical(self, "Koneksi Gagal", f"Gagal konek ke database:\n{e}")

    # ==================== TAMPIL DATA ====================
    def tampil_data(self):
        try:
            self.cursor.execute("SELECT * FROM mata_kuliah")
            hasil = self.cursor.fetchall()
            self.ui.tableWidget.setRowCount(0)
            self.ui.tableWidget.setColumnCount(4)
            self.ui.tableWidget.setHorizontalHeaderLabels([
                "KD_Matakuliah", "Nama_Matakuliah", "Jumlah_SKS", "semester"
            ])

            for row_number, row_data in enumerate(hasil):
                self.ui.tableWidget.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    self.ui.tableWidget.setItem(row_number, column_number, QTableWidgetItem(str(data)))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menampilkan data: {e}")

    # ==================== TAMBAH DATA ====================
    def tambah_data(self):
        kd = self.ui.kD_MatakuliahLineEdit.text()
        nama = self.ui.nama_MatakuliahLineEdit.text()
        sks = self.ui.jumlah_SKSLineEdit.text()
        semester = self.ui.semesterLineEdit.text()

        if kd == "" or nama == "":
            QMessageBox.warning(self, "Input Kurang", "KD_Matakuliah dan Nama_Matakuliah wajib diisi!")
            return

        try:
            sql = "INSERT INTO mata_kuliah (KD_Matakuliah, Nama_Matakuliah, Jumlah_SKS, semester) VALUES (%s, %s, %s, %s)"
            self.cursor.execute(sql, (kd, nama, sks, semester))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil ditambahkan!")
            self.tampil_data()
            self.clear_form()
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", f"Gagal menambah data: {e}")

    # ==================== EDIT DATA ====================
    def edit_data(self):
        kd = self.ui.kD_MatakuliahLineEdit.text()
        nama = self.ui.nama_MatakuliahLineEdit.text()
        sks = self.ui.jumlah_SKSLineEdit.text()
        semester = self.ui.semesterLineEdit.text()

        if kd == "":
            QMessageBox.warning(self, "Peringatan", "KD_Matakuliah harus diisi untuk edit!")
            return

        try:
            sql = "UPDATE mata_kuliah SET Nama_Matakuliah=%s, Jumlah_SKS=%s, semester=%s WHERE KD_Matakuliah=%s"
            self.cursor.execute(sql, (nama, sks, semester, kd))
            self.conn.commit()
            QMessageBox.information(self, "Sukses", "Data berhasil diedit!")
            self.tampil_data()
            self.clear_form()
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Error", f"Gagal mengedit data: {e}")

    # ==================== HAPUS DATA ====================
    def hapus_data(self):
        kd = self.ui.kD_MatakuliahLineEdit.text()
        if kd == "":
            QMessageBox.warning(self, "Peringatan", "Pilih data dulu untuk dihapus!")
            return

        konfirmasi = QMessageBox.question(
            self, "Konfirmasi", f"Yakin ingin menghapus KD_Matakuliah {kd}?",
            QMessageBox.Yes | QMessageBox.No
        )
        if konfirmasi == QMessageBox.Yes:
            try:
                sql = "DELETE FROM mata_kuliah WHERE KD_Matakuliah=%s"
                self.cursor.execute(sql, (kd,))
                self.conn.commit()
                QMessageBox.information(self, "Sukses", "Data berhasil dihapus!")
                self.tampil_data()
                self.clear_form()
            except mysql.connector.Error as e:
                QMessageBox.critical(self, "Error", f"Gagal menghapus data: {e}")

    # ==================== ISI DATA KE FORM ====================
    def isi_ke_form(self, row, column):
        self.ui.kD_MatakuliahLineEdit.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.nama_MatakuliahLineEdit.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.jumlah_SKSLineEdit.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.semesterLineEdit.setText(self.ui.tableWidget.item(row, 3).text())

    # ==================== CLEAR FORM ====================
    def clear_form(self):
        self.ui.kD_MatakuliahLineEdit.clear()
        self.ui.nama_MatakuliahLineEdit.clear()
        self.ui.jumlah_SKSLineEdit.clear()
        self.ui.semesterLineEdit.clear()
