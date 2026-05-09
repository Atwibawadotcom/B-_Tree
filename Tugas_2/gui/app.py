from PySide6.QtWidgets import *

from engine.database_engine import DatabaseEngine
from entities.mahasiswa import Mahasiswa

class MainWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.db = DatabaseEngine()

        self.setWindowTitle("Database Mahasiswa B+Tree")

        self.resize(700, 500)

        layout = QVBoxLayout()

        # INPUT
        self.nim_input = QLineEdit()
        self.nim_input.setPlaceholderText("NIM")

        self.nama_input = QLineEdit()
        self.nama_input.setPlaceholderText("Nama")

        self.prodi_input = QLineEdit()
        self.prodi_input.setPlaceholderText("Prodi")

        layout.addWidget(self.nim_input)
        layout.addWidget(self.nama_input)
        layout.addWidget(self.prodi_input)

        # BUTTON
        btn_insert = QPushButton("INSERT")
        btn_search = QPushButton("SEARCH")
        btn_update = QPushButton("UPDATE")
        btn_delete = QPushButton("DELETE")

        layout.addWidget(btn_insert)
        layout.addWidget(btn_search)
        layout.addWidget(btn_update)
        layout.addWidget(btn_delete)

        # TABLE
        self.table = QTableWidget()

        self.table.setColumnCount(3)

        self.table.setHorizontalHeaderLabels(
            ["NIM", "Nama", "Prodi"]
        )

        layout.addWidget(self.table)

        self.setLayout(layout)

        # EVENT
        btn_insert.clicked.connect(self.insert_data)
        btn_search.clicked.connect(self.search_data)
        btn_update.clicked.connect(self.update_data)
        btn_delete.clicked.connect(self.delete_data)

        self.load_table()

    # ==========================
    # LOAD TABLE
    # ==========================

    def load_table(self):

        data = self.db.get_all_mahasiswa()

        self.table.setRowCount(len(data))

        for row, mhs in enumerate(data):

            self.table.setItem(
                row, 0,
                QTableWidgetItem(str(mhs.nim))
            )

            self.table.setItem(
                row, 1,
                QTableWidgetItem(mhs.nama)
            )

            self.table.setItem(
                row, 2,
                QTableWidgetItem(mhs.kode_prodi)
            )

    # ==========================
    # INSERT
    # ==========================

    def insert_data(self):

        mhs = Mahasiswa(
            int(self.nim_input.text()),
            self.nama_input.text(),
            self.prodi_input.text()
        )

        self.db.insert_mahasiswa(mhs)

        self.load_table()

    # ==========================
    # SEARCH
    # ==========================

    def search_data(self):

        nim = int(self.nim_input.text())

        mhs = self.db.search_mahasiswa(nim)

        if mhs:

            QMessageBox.information(
                self,
                "Ditemukan",
                f"{mhs.nama} - {mhs.kode_prodi}"
            )

        else:

            QMessageBox.warning(
                self,
                "Error",
                "Data tidak ditemukan"
            )

    # ==========================
    # UPDATE
    # ==========================

    def update_data(self):

        self.db.update_mahasiswa(
            int(self.nim_input.text()),
            self.nama_input.text(),
            self.prodi_input.text()
        )

        self.load_table()

    # ==========================
    # DELETE
    # ==========================

    def delete_data(self):

        self.db.delete_mahasiswa(
            int(self.nim_input.text())
        )

        self.load_table()