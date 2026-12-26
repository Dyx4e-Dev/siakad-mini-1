class Mahasiswa:
    def __init__(self, nim, nama, prodi, angkatan):
        self.__nim = nim
        self.__nama = nama
        self.__prodi = prodi
        self.__angkatan = angkatan

    def get_nim(self):
        return self.__nim

    def get_nama(self):
        return self.__nama

    def get_prodi(self):
        return self.__prodi

    def get_angkatan(self):
        return self.__angkatan

    def set_nama(self, nama):
        if not nama.strip():
            raise ValueError("Nama tidak boleh kosong.")
        self.__nama = nama

    def set_prodi(self, prodi):
        if not prodi.strip():
            raise ValueError("Program studi tidak boleh kosong.")
        self.__prodi = prodi

    def tampilkan_info(self):
        return {
            "nim": self.__nim,
            "nama": self.__nama,
            "prodi": self.__prodi,
            "angkatan": self.__angkatan
        }