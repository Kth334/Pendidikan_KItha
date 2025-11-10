# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow

# Import UI utama
from ui_form import Ui_MainWindow

# Import form tambahan
from mahasiswa import Mahasiswa
from dosen import Dosen
from nilai import Nilai
from matakuliah import MataKuliah  # 🟢 Tambahan baru


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Inisialisasi semua form (belum ditampilkan)
        self.form_mahasiswa = Mahasiswa()
        self.form_dosen = Dosen()
        self.form_nilai = Nilai()
        self.form_matakuliah = MataKuliah()  # 🟢 Tambahan baru

        # === Hubungkan menu bar ke form masing-masing ===
        if hasattr(self.ui, "actionmahasiswa"):
            self.ui.actionmahasiswa.triggered.connect(self.buka_form_mahasiswa)

        if hasattr(self.ui, "actiondosen"):
            self.ui.actiondosen.triggered.connect(self.buka_form_dosen)

        if hasattr(self.ui, "actionnilai_akhir"):
            self.ui.actionnilai_akhir.triggered.connect(self.buka_form_nilai)

        # 🟢 Tambahkan koneksi untuk menu "Mata Kuliah"
        if hasattr(self.ui, "actionmata_kuliah"):
            self.ui.actionmata_kuliah.triggered.connect(self.buka_form_matakuliah)

    # ====================================================
    def buka_form_mahasiswa(self):
        """Tampilkan form Mahasiswa."""
        self.form_mahasiswa.show()
        self.form_mahasiswa.raise_()
        self.form_mahasiswa.activateWindow()
        print("Form Mahasiswa dibuka")

    def buka_form_dosen(self):
        """Tampilkan form Dosen."""
        self.form_dosen.show()
        self.form_dosen.raise_()
        self.form_dosen.activateWindow()
        print("Form Dosen dibuka")

    def buka_form_nilai(self):
        """Tampilkan form Nilai."""
        self.form_nilai.show()
        self.form_nilai.raise_()
        self.form_nilai.activateWindow()
        print("Form Nilai dibuka")

    def buka_form_matakuliah(self):
        """Tampilkan form Mata Kuliah."""
        self.form_matakuliah.show()
        self.form_matakuliah.raise_()
        self.form_matakuliah.activateWindow()
        print("Form Mata Kuliah dibuka")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
