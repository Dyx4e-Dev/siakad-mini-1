"""Seed data Mini SIAKAD, dibuat dari export mini_siakad.sql.

Letakkan di folder utama project (sejajar dengan .env).

    python seed_data.py          # isi data, lalu verifikasi
    python seed_data.py --cek    # hanya bandingkan, tidak mengubah apa pun

Password: admin123, dosen123, mahasiswa123 (hanya untuk tes lokal).

Script ini hanya menambah baris yang belum ada (INSERT).
Tidak ada UPDATE atau DELETE.
"""
import sys

from mysql.connector import Error

from app.core.database import get_connection
from app.core.security import verify_password

# Urutan tabel mengikuti foreign key: induk dulu, baru anak.
DATA = [
    ('users', ('id', 'username', 'password_hash', 'role', 'nama', 'is_active', 'created_at', 'updated_at'), [
        (1, 'admin', 'pbkdf2_sha256$600000$f9aff40b9a62f89bbf5cc0b24903cf61$14f2d60eec47790ac48e22b9cb18251bdc955d375af4bf4df831d1a0e40e867d', 'admin', 'admin', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (2, 'dosen01', 'pbkdf2_sha256$600000$b596e630d4ed7ebc97e9f4ca66240b20$3283f9f28458f2f4910bcb3c2907770df89a074d63f39292abcfbfb71a8a8734', 'dosen', 'Dr. Andi Saputra, M.Kom', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (3, 'dosen02', 'pbkdf2_sha256$600000$00dca0fd27d21a75872bd8ca42b5f057$19084b13c24570d3dcaeba478ae433974b59a44b3eda35039cfc8afb60aa5374', 'dosen', 'Siti Rahmawati, M.Kom', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (4, 'dosen03', 'pbkdf2_sha256$600000$080aa8e6955ae288f6d10807d8406cc2$59a8067ae2e185e190b9baaccde04bbc1ed11b897e7bbc2283d6132bcf0c32d9', 'dosen', 'Budi Santoso, M.T', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (5, 'dosen04', 'pbkdf2_sha256$600000$3e5aa144d10d307eec1d8bf1b887d3e9$5f24f785580799d17c96244c4e8fed23ab29d5b850dfc939d762acbed3fc1403', 'dosen', 'Dewi Anggraini, M.Kom', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (6, 'dosen05', 'pbkdf2_sha256$600000$675ade28a761a0a868a91edd0a60711c$b2dafc2649bc399e65d7dbbea541fa357d774367afbc3a8a6dd3e9ce8dcbd892', 'dosen', 'Rizky Pratama, M.Kom', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (7, 'dosen06', 'pbkdf2_sha256$600000$2565aefa884d84a47a1a6df4b7452f04$6973fa7f76db7bc0ec4b738eaf2958f81de78ceacecb8d18dc2a9b3e515737d3', 'dosen', 'Agus Setiawan, M.T', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (8, 'dosen07', 'pbkdf2_sha256$600000$269b616fae1ad86c53a85614d08c0ef6$719d2956c7e04dfa27cbddb1f475419ae7be2205bf9b4ac25608bfc1a82d8d4e', 'dosen', 'Rina Marlina, M.Kom', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (9, 'mhs001', 'pbkdf2_sha256$600000$0741ece860d655f9af0dd05e7ecb4599$f0dc32d1748fade1d4f02ef4051021c6061a275e82c4be0ae1a5e30d2d2b0722', 'mahasiswa', 'Dika pida ismail', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (10, 'mhs002', 'pbkdf2_sha256$600000$4f3a21b8d84f380a8cf54606b0422e2d$7909288aef00236d62788b74e040ccd3a07c934481b552b28f3f43dc4c276b51', 'mahasiswa', 'Muhammad Luthfi Afandi', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (11, 'mhs003', 'pbkdf2_sha256$600000$214014b5762e5587006c387c8da01adc$b2dc1b12356602f0b47476b45bb0e565f34fa959de3b41d397df1be3ae18840d', 'mahasiswa', 'Muhammad Rafly AL Bukhari', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (12, 'mhs004', 'pbkdf2_sha256$600000$e6457d93b786c5492a61b0952fe6cb9b$35ad0f2c3e95c724201769fea519da1e8158499b71a519acabb6964f55222fcb', 'mahasiswa', 'Mochammad Rochiim Tri Rabani', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (13, 'mhs005', 'pbkdf2_sha256$600000$180bd489a541c4d84670c8c872989fe1$1b6e4117a6085663f287508941c7d4ebd07c66971c0f35fcdacfeec62f4ae9d5', 'mahasiswa', 'Sindi Aulia', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
    ]),
    ('dosen', ('id', 'user_id', 'nidn', 'nama', 'prodi', 'created_at'), [
        (1, 2, '0012345601', 'Dr. Andi Saputra, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
        (2, 3, '0012345602', 'Siti Rahmawati, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
        (3, 4, '0012345603', 'Budi Santoso, M.T', 'Teknik Informatika', '2026-12-23 14:24:45'),
        (4, 5, '0012345604', 'Dewi Anggraini, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
        (5, 6, '0012345605', 'Rizky Pratama, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
        (6, 7, '0012345606', 'Agus Setiawan, M.T', 'Teknik Informatika', '2026-12-23 14:24:45'),
        (7, 8, '0012345607', 'Rina Marlina, M.Kom', 'Teknik Informatika', '2026-12-23 14:24:45'),
    ]),
    ('mahasiswa', ('id', 'user_id', 'nim', 'nama', 'prodi', 'angkatan', 'created_at'), [
        (1, 9, '25552011148', 'Dika pida ismail', 'Teknik Informatika', 2025, '2026-12-23 14:44:53'),
        (2, 10, '25552011116', 'Muhammad Luthfi Afandi', 'Teknik Informatika', 2025, '2026-12-23 14:44:53'),
        (3, 11, '25552011115', 'Muhammad Rafly AL Bukhari', 'Teknik Informatika', 2025, '2026-12-23 14:44:53'),
        (4, 12, '25552011123', 'Mochammad Rochiim Tri Rabani', 'Teknik Informatika', 2025, '2026-12-23 14:44:53'),
        (5, 13, '25552011098', 'Sindi Aulia', 'Teknik Informatika', 2025, '2026-12-23 14:44:53'),
    ]),
    ('mata_kuliah', ('id', 'kode_mk', 'nama_mk', 'sks', 'created_at'), [
        (1, 'MK001', 'Algoritma dan Pemrograman', 3, '2026-12-23 14:35:11'),
        (2, 'MK002', 'Basis Data', 3, '2026-12-23 14:35:11'),
        (3, 'MK003', 'Pemrograman Web', 3, '2026-12-23 14:35:11'),
        (4, 'MK004', 'Struktur Data', 3, '2026-12-23 14:35:11'),
        (5, 'MK005', 'Matematika Diskrit', 3, '2026-12-23 14:35:11'),
        (6, 'MK006', 'Sistem Operasi', 3, '2026-12-23 14:35:11'),
        (7, 'MK007', 'Jaringan Komputer', 4, '2026-12-23 14:35:11'),
    ]),
    ('kelas_kuliah', ('id', 'kode_kelas', 'mata_kuliah_id', 'dosen_id', 'nama_kelas', 'semester', 'tahun_ajaran', 'kapasitas', 'created_at'), [
        (1, 'KLS001', 1, 1, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
        (2, 'KLS002', 2, 2, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
        (3, 'KLS003', 3, 3, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
        (4, 'KLS004', 4, 4, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
        (5, 'KLS005', 5, 5, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
        (6, 'KLS006', 6, 6, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
        (7, 'KLS007', 7, 7, 'TIFRP25F', 'Ganjil', '2026/2027', 40, '2026-12-23 14:36:30'),
    ]),
    ('jadwal', ('id', 'kelas_id', 'hari', 'jam_mulai', 'jam_selesai', 'ruangan'), [
        (1, 1, 'Senin', '8:00:00', '10:30:00', 'C301'),
        (2, 2, 'Senin', '10:30:00', '13:00:00', 'C104'),
        (3, 3, 'Selasa', '8:00:00', '10:30:00', 'C103'),
        (4, 4, 'Selasa', '10:30:00', '13:00:00', 'C303'),
        (5, 5, 'Rabu', '8:00:00', '10:30:00', 'C301'),
        (6, 6, 'Kamis', '8:00:00', '10:30:00', 'C203'),
        (7, 7, 'Jumat', '8:00:00', '10:30:00', 'C202'),
    ]),
    ('krs', ('id', 'mahasiswa_id', 'kelas_id', 'tanggal_pengambilan', 'status'), [
        (1, 1, 1, '2026-12-23 21:45:11', 'diambil'),
        (2, 1, 2, '2026-12-23 21:45:11', 'diambil'),
        (3, 1, 3, '2026-12-23 21:45:11', 'diambil'),
        (4, 1, 4, '2026-12-23 21:45:11', 'diambil'),
        (5, 1, 5, '2026-12-23 21:45:11', 'diambil'),
        (6, 1, 6, '2026-12-23 21:45:11', 'diambil'),
        (7, 1, 7, '2026-12-23 21:45:11', 'diambil'),
        (8, 2, 1, '2026-12-23 21:45:11', 'diambil'),
        (9, 2, 2, '2026-12-23 21:45:11', 'diambil'),
        (10, 2, 3, '2026-12-23 21:45:11', 'diambil'),
        (11, 2, 4, '2026-12-23 21:45:11', 'diambil'),
        (12, 2, 5, '2026-12-23 21:45:11', 'diambil'),
        (13, 2, 6, '2026-12-23 21:45:11', 'diambil'),
        (14, 2, 7, '2026-12-23 21:45:11', 'diambil'),
        (15, 3, 1, '2026-12-23 21:45:11', 'diambil'),
        (16, 3, 2, '2026-12-23 21:45:11', 'diambil'),
        (17, 3, 3, '2026-12-23 21:45:11', 'diambil'),
        (18, 3, 4, '2026-12-23 21:45:11', 'diambil'),
        (19, 3, 5, '2026-12-23 21:45:11', 'diambil'),
        (20, 3, 6, '2026-12-23 21:45:11', 'diambil'),
        (21, 3, 7, '2026-12-23 21:45:11', 'diambil'),
        (22, 4, 1, '2026-12-23 21:45:11', 'diambil'),
        (23, 4, 2, '2026-12-23 21:45:11', 'diambil'),
        (24, 4, 3, '2026-12-23 21:45:11', 'diambil'),
        (25, 4, 4, '2026-12-23 21:45:11', 'diambil'),
        (26, 4, 5, '2026-12-23 21:45:11', 'diambil'),
        (27, 4, 6, '2026-12-23 21:45:11', 'diambil'),
        (28, 4, 7, '2026-12-23 21:45:11', 'diambil'),
        (29, 5, 1, '2026-12-23 21:45:11', 'diambil'),
        (30, 5, 2, '2026-12-23 21:45:11', 'diambil'),
        (31, 5, 3, '2026-12-23 21:45:11', 'diambil'),
        (32, 5, 4, '2026-12-23 21:45:11', 'diambil'),
        (33, 5, 5, '2026-12-23 21:45:11', 'diambil'),
        (34, 5, 6, '2026-12-23 21:45:11', 'diambil'),
        (35, 5, 7, '2026-12-23 21:45:11', 'diambil'),
    ]),
    ('nilai', ('id', 'krs_id', 'kehadiran', 'tugas', 'uts', 'uas', 'nilai_akhir', 'nilai_huruf', 'updated_at'), [
        (1, 1, '95.00', '90.00', '90.00', '95.00', '92.00', 'A', '2026-12-23 14:57:07'),
        (2, 2, '90.00', '85.00', '80.00', '85.00', '85.00', 'A', '2026-12-23 14:57:07'),
        (3, 3, '85.00', '80.00', '75.00', '80.00', '80.00', 'B', '2026-12-23 14:57:07'),
        (4, 4, '75.00', '70.00', '65.00', '70.00', '70.00', 'C', '2026-12-23 14:57:07'),
        (5, 5, '60.00', '55.00', '50.00', '55.00', '55.00', 'D', '2026-12-23 14:57:07'),
        (6, 6, '95.00', '90.00', '90.00', '95.00', '92.00', 'A', '2026-12-23 14:57:07'),
        (7, 7, '40.00', '45.00', '35.00', '40.00', '40.00', 'E', '2026-12-23 14:57:07'),
        (8, 8, '90.00', '85.00', '80.00', '85.00', '85.00', 'A', '2026-12-23 14:57:07'),
        (9, 9, '85.00', '80.00', '75.00', '80.00', '80.00', 'B', '2026-12-23 14:57:07'),
        (10, 10, '80.00', '75.00', '70.00', '75.00', '75.00', 'B', '2026-12-23 14:57:07'),
        (11, 11, '75.00', '70.00', '65.00', '70.00', '70.00', 'C', '2026-12-23 14:57:07'),
        (12, 12, '65.00', '60.00', '55.00', '60.00', '60.00', 'D', '2026-12-23 14:57:07'),
        (13, 13, '90.00', '85.00', '80.00', '85.00', '85.00', 'A', '2026-12-23 14:57:07'),
        (14, 14, '45.00', '40.00', '35.00', '40.00', '40.00', 'E', '2026-12-23 14:57:07'),
        (15, 15, '85.00', '80.00', '75.00', '80.00', '80.00', 'B', '2026-12-23 14:57:07'),
        (16, 16, '90.00', '85.00', '80.00', '85.00', '85.00', 'A', '2026-12-23 14:57:07'),
        (17, 17, '75.00', '70.00', '65.00', '70.00', '70.00', 'C', '2026-12-23 14:57:07'),
        (18, 18, '60.00', '55.00', '50.00', '55.00', '55.00', 'D', '2026-12-23 14:57:07'),
        (19, 19, '40.00', '45.00', '35.00', '40.00', '40.00', 'E', '2026-12-23 14:57:07'),
        (20, 20, '95.00', '90.00', '90.00', '95.00', '92.00', 'A', '2026-12-23 14:57:07'),
        (21, 21, '80.00', '75.00', '70.00', '75.00', '75.00', 'B', '2026-12-23 14:57:07'),
        (22, 22, '75.00', '70.00', '65.00', '70.00', '70.00', 'C', '2026-12-23 14:57:07'),
        (23, 23, '85.00', '80.00', '75.00', '80.00', '80.00', 'B', '2026-12-23 14:57:07'),
        (24, 24, '90.00', '85.00', '80.00', '85.00', '85.00', 'A', '2026-12-23 14:57:07'),
        (25, 25, '55.00', '50.00', '45.00', '50.00', '50.00', 'D', '2026-12-23 14:57:07'),
        (26, 26, '45.00', '40.00', '35.00', '40.00', '40.00', 'E', '2026-12-23 14:57:07'),
        (27, 27, '80.00', '75.00', '70.00', '75.00', '75.00', 'B', '2026-12-23 14:57:07'),
        (28, 28, '95.00', '90.00', '90.00', '95.00', '92.00', 'A', '2026-12-23 14:57:07'),
        (29, 29, '60.00', '55.00', '50.00', '55.00', '55.00', 'D', '2026-12-23 14:57:07'),
        (30, 30, '75.00', '70.00', '65.00', '70.00', '70.00', 'C', '2026-12-23 14:57:07'),
        (31, 31, '85.00', '80.00', '75.00', '80.00', '80.00', 'B', '2026-12-23 14:57:07'),
        (32, 32, '90.00', '85.00', '80.00', '85.00', '85.00', 'A', '2026-12-23 14:57:07'),
        (33, 33, '40.00', '45.00', '35.00', '40.00', '40.00', 'E', '2026-12-23 14:57:07'),
        (34, 34, '95.00', '90.00', '90.00', '95.00', '92.00', 'A', '2026-12-23 14:57:07'),
        (35, 35, '80.00', '75.00', '70.00', '75.00', '75.00', 'B', '2026-12-23 14:57:07'),
    ]),
]

def samakan(table, cols, lama, baru):
    """Abaikan beda salt hash PBKDF2 dan waktu ubah di tabel users."""
    if table != "users" or not verify_password(
        baru[cols.index("role")] + "123", lama[cols.index("password_hash")]
    ):
        return lama
    hasil = list(lama)
    for kolom in ("password_hash", "updated_at"):
        hasil[cols.index(kolom)] = baru[cols.index(kolom)]
    return tuple(hasil)


def normal(row):
    return tuple(v if v is None or isinstance(v, int) else str(v) for v in row)


def baca(cursor, table, cols):
    """Kembalikan {id: baris} dari database tujuan."""
    daftar = ", ".join(f"`{c}`" for c in cols)
    cursor.execute(f"SELECT {daftar} FROM `{table}`")
    return {r[0]: normal(r) for r in cursor.fetchall()}


def seed(cursor):
    for table, cols, rows in DATA:
        ada = baca(cursor, table, cols)
        daftar = ", ".join(f"`{c}`" for c in cols)
        tanda = ", ".join(["%s"] * len(cols))
        baru = []
        for row in rows:
            if row[0] in ada:
                ada[row[0]] = samakan(table, cols, ada[row[0]], row)
            if row[0] not in ada:
                baru.append(row)
            elif ada[row[0]] != row:
                beda = [c for c, a, b in zip(cols, ada[row[0]], row) if a != b]
                raise ValueError(
                    f"{table} id={row[0]} sudah ada dengan isi berbeda "
                    f"(kolom: {', '.join(beda)})"
                )
        if baru:
            cursor.executemany(
                f"INSERT INTO `{table}` ({daftar}) VALUES ({tanda})", baru
            )
        print(f"{table:<13} ditambah {len(baru):>2}, dilewati {len(rows) - len(baru):>2}")


def cek(cursor):
    cocok = True
    for table, cols, rows in DATA:
        ada = baca(cursor, table, cols)
        sumber = {r[0]: r for r in rows}
        for i in sumber.keys() & ada.keys():
            ada[i] = samakan(table, cols, ada[i], sumber[i])
        kurang = sorted(sumber.keys() - ada.keys())
        lebih = sorted(ada.keys() - sumber.keys())
        beda = sorted(i for i in sumber.keys() & ada.keys() if sumber[i] != ada[i])
        if kurang or lebih or beda:
            cocok = False
            print(f"{table:<13} BEDA  kurang={kurang} lebih={lebih} isi_beda={beda}")
        else:
            print(f"{table:<13} SAMA  ({len(rows)} baris)")
    return cocok


def main():
    conn = get_connection()
    if conn is None:
        return 1
    try:
        cursor = conn.cursor()
        # Timestamp di file export ditulis dalam UTC.
        cursor.execute("SET time_zone = '+00:00'")
        conn.commit()
        conn.start_transaction()
        if "--cek" not in sys.argv:
            seed(cursor)
            conn.commit()
            print("Seeding selesai.\n")
        hasil = cek(cursor)
        conn.rollback()
        print("\nHASIL: data sama dengan sumber." if hasil else "\nHASIL: ada perbedaan.")
        return 0 if hasil else 2
    except (Error, ValueError) as e:
        conn.rollback()
        print(f"Gagal, semua perubahan dibatalkan: {e}")
        return 1
    finally:
        conn.close()


if __name__ == "__main__":
    sys.exit(main())
