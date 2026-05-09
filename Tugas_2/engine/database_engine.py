from engine.bplustree import BPlusTree
from engine.storage import StorageEngine
from entities.mahasiswa import Mahasiswa

class DatabaseEngine:

    def __init__(self):

        self.index_tree = BPlusTree(3)

        self.storage_mhs = StorageEngine.load(
            "data/mahasiswa.json"
        )

        # rebuild index
        for nim in self.storage_mhs:
            self.index_tree.insert(int(nim), nim)

    # CREATE
    def insert_mahasiswa(self, mhs):

        data = mhs.to_dict()

        nim = str(data["NIM"])

        self.storage_mhs[nim] = data

        self.index_tree.insert(int(nim), nim)

        StorageEngine.save(
            self.storage_mhs,
            "data/mahasiswa.json"
        )

    # READ
    def search_mahasiswa(self, nim):

        ref = self.index_tree.search(int(nim))

        if ref:

            data = self.storage_mhs[ref]

            return Mahasiswa.from_dict(data)

        return None

    # UPDATE
    def update_mahasiswa(self, nim, nama, prodi):

        ref = self.index_tree.search(int(nim))

        if ref:

            self.storage_mhs[ref]["NAMA"] = nama
            self.storage_mhs[ref]["KODE_PRODI"] = prodi

            StorageEngine.save(
                self.storage_mhs,
                "data/mahasiswa.json"
            )

    # DELETE
    def delete_mahasiswa(self, nim):

        ref = self.index_tree.search(int(nim))

        if ref:

            del self.storage_mhs[ref]

            self.index_tree.delete(int(nim))

            StorageEngine.save(
                self.storage_mhs,
                "data/mahasiswa.json"
            )

    # GET ALL
    def get_all_mahasiswa(self):

        result = []

        for data in self.storage_mhs.values():

            result.append(
                Mahasiswa.from_dict(data)
            )

        return result