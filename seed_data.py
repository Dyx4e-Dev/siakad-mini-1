"""Seed data Mini SIAKAD, dibuat dari export mini_siakad.sql.

Letakkan di folder utama project (sejajar dengan .env).

    python seed_data.py          # isi data, lalu verifikasi
    python seed_data.py --cek    # hanya bandingkan, tidak mengubah apa pun

Script ini hanya menambah baris yang belum ada (INSERT).
Tidak ada UPDATE atau DELETE.
"""
import sys

from mysql.connector import Error

from app.core.database import get_connection

# Urutan tabel mengikuti foreign key: induk dulu, baru anak.
DATA = [
    ('users', ('id', 'username', 'password_hash', 'role', 'is_active', 'created_at', 'updated_at'), [
        (1, 'admin', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'admin', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (2, 'dosen01', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (3, 'dosen02', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (4, 'dosen03', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (5, 'dosen04', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (6, 'dosen05', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (7, 'dosen06', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (8, 'dosen07', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'dosen', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (9, 'mhs001', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (10, 'mhs002', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (11, 'mhs003', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (12, 'mhs004', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
        (13, 'mhs005', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'mahasiswa', 1, '2026-12-23 14:23:14', '2026-12-23 14:23:14'),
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
        (5, 13, ' 25552011098', 'Sindi Aulia', 'Teknik Informatika', 2025, '2026-12-23 14:44:53'),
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
