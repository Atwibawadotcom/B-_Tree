class Mahasiswa:

    def __init__(self, nim, nama, kode_prodi):

        self.nim = nim
        self.nama = nama
        self.kode_prodi = kode_prodi

    def to_dict(self):

        return {
            "NIM": self.nim,
            "NAMA": self.nama,
            "KODE_PRODI": self.kode_prodi
        }

    @staticmethod
    def from_dict(data):

        return Mahasiswa(
            data["NIM"],
            data["NAMA"],
            data["KODE_PRODI"]
        )