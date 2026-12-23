# SIAKAD Mini

Aplikasi Sistem Informasi Akademik berbasis Command Line Interface (CLI) yang menggunakan Python dan MySQL/MariaDB.

## Deskripsi dan Tujuan

SIAKAD Mini merupakan proyek akademik untuk menyediakan dasar autentikasi dan pengelolaan akun sistem akademik melalui terminal. Aplikasi menghubungkan pengguna ke database MySQL/MariaDB dan menampilkan dashboard sesuai role.

Implementasi saat ini berfokus pada login, sesi pengguna, pembuatan admin pertama, dan pembuatan akun dosen atau mahasiswa oleh admin. Skema database juga mencakup data akademik, tetapi sebagian besar fitur akademik belum tersedia di aplikasi.

## Fitur

### Sudah diimplementasikan

- Login dengan username dan password serta pemeriksaan status aktif akun.
- Logout dan sesi autentikasi selama proses aplikasi berjalan.
- Hash password PBKDF2-HMAC-SHA256 dengan salt acak.
- Pembuatan admin pertama secara interaktif.
- Pembuatan akun dosen dan mahasiswa oleh admin, termasuk data profil dasar.
- Pemeriksaan role pada fungsi pembuatan akun.
- Skrip pemeriksaan koneksi database dan daftar tabel.
- Skrip pengaturan ulang password admin.
- Skema database untuk pengguna, dosen, mahasiswa, mata kuliah, kelas, jadwal, KRS, dan nilai.

### Belum diimplementasikan

Menu jadwal mengajar, data mahasiswa, input nilai, profil mahasiswa, KRS, jadwal kuliah, dan penayangan nilai baru ditampilkan di dashboard. Saat dipilih, aplikasi menampilkan pesan bahwa fitur belum tersedia. Modul untuk beberapa fitur tersebut masih kosong.

## Teknologi

- **Python** untuk aplikasi CLI.
- **MySQL/MariaDB** sebagai database relasional.
- **mysql-connector-python** untuk koneksi database.
- **python-dotenv** untuk memuat konfigurasi dari `.env`.
- **Rich** untuk prompt dan tampilan terminal.
- **pytest** tercantum sebagai dependensi pengujian.
- **Git** untuk version control.

Versi dependensi dipatok di `requirements.txt`. Repository tidak menetapkan versi minimum Python secara eksplisit.

## Struktur Folder

```text
siakad-mini-1/
├── .env.example               # Contoh konfigurasi koneksi database
├── .gitignore                 # File dan direktori yang diabaikan Git
├── README.md                  # Dokumentasi project
├── requirements.txt           # Dependensi Python dan versinya
├── create_admin.py            # Membuat akun admin pertama
├── reset_admin.py             # Mengatur ulang password admin
├── test_conection.py          # Memeriksa koneksi dan tabel database
├── app/                       # Kode utama aplikasi CLI
│   ├── __init__.py            # Menandai app sebagai package Python
│   ├── main.py                # Entry point, login, dan dashboard role
│   ├── auth/                  # Autentikasi dan pengelolaan sesi
│   │   ├── __init__.py        # Menandai auth sebagai package Python
│   │   ├── login.py           # Validasi login dan logout
│   │   └── session.py         # Menyimpan status pengguna yang login
│   ├── core/                  # Komponen inti database dan keamanan
│   │   ├── __init__.py        # Mengekspor get_connection
│   │   ├── database.py        # Memuat .env dan membuka koneksi DB
│   │   └── security.py        # Hash dan verifikasi password
│   ├── models/                # Lokasi model entitas data
│   │   ├── __init__.py        # Menandai models sebagai package Python
│   │   ├── mahasiswa.py      # Placeholder model mahasiswa (kosong)
│   │   └── user.py           # Placeholder model pengguna (kosong)
│   ├── modules/               # Modul fitur aplikasi
│   │   ├── __init__.py        # Menandai modules sebagai package Python
│   │   ├── admin.py           # Pembuatan akun dosen/mahasiswa
│   │   ├── dosen.py           # Placeholder fitur dosen (kosong)
│   │   ├── krs.py             # Placeholder fitur KRS (kosong)
│   │   ├── mahasiswa.py      # Placeholder fitur mahasiswa (kosong)
│   │   ├── mata_kuliah.py    # Placeholder mata kuliah (kosong)
│   │   └── nilai.py           # Placeholder fitur nilai (kosong)
│   ├── services/              # Layanan dan pemeriksaan hak akses
│   │   ├── __init__.py        # Menandai services sebagai package Python
│   │   └── access_control.py  # Pemeriksaan sesi dan role
│   └── utils/                 # Fungsi bantu umum
│       ├── __init__.py        # Menandai utils sebagai package Python
│       └── helpers.py         # Placeholder helper (kosong)
├── database/                  # Skema database
│   └── schema.sql             # Membuat database dan tabel akademik
└── test/                      # Direktori pengujian
    └── __init__.py            # Belum ada test otomatis di direktori ini
```

### Fungsi file

| File/folder | Fungsi |
| --- | --- |
| `.env.example` | Contoh konfigurasi koneksi database; salin menjadi `.env` lokal. |
| `.gitignore` | Mengecualikan `.env`, virtual environment, cache, dan konfigurasi IDE dari Git. |
| `requirements.txt` | Daftar dependensi Python beserta versi yang digunakan. |
| `create_admin.py` | Membuat admin pertama jika belum terdapat admin di database. |
| `reset_admin.py` | Mengatur ulang password akun admin yang dipilih. |
| `test_conection.py` | Memeriksa koneksi, database aktif, versi server, dan daftar tabel. Nama file di repository memang `conection`. |
| `app/main.py` | Entry point CLI: login, dashboard role, dan logout. |
| `app/auth/login.py` | Memeriksa kredensial dan status akun, lalu memulai sesi ketika login berhasil. |
| `app/auth/session.py` | Menyimpan dan mengelola pengguna yang sedang login di memori proses. |
| `app/core/database.py` | Memuat `.env` dari root proyek dan menyediakan koneksi database. |
| `app/core/security.py` | Membuat dan memverifikasi hash password PBKDF2-HMAC-SHA256. |
| `app/core/__init__.py` | Mengekspor fungsi `get_connection` dari modul database. |
| `app/modules/admin.py` | Membuat akun dosen/mahasiswa dan data profil awalnya; fungsi ini dibatasi untuk admin. |
| `app/services/access_control.py` | Menyediakan pemeriksaan sesi dan role melalui `has_role()` dan `require_role()`. |
| `app/models/user.py`, `app/models/mahasiswa.py` | Lokasi model pengguna dan mahasiswa; saat ini kosong. |
| `app/modules/dosen.py`, `app/modules/krs.py`, `app/modules/mahasiswa.py`, `app/modules/mata_kuliah.py`, `app/modules/nilai.py` | Placeholder modul fitur; saat ini kosong/belum diimplementasikan. |
| `app/utils/helpers.py` | Lokasi fungsi bantu umum; saat ini kosong. |
| `database/schema.sql` | Membuat database `mini_siakad` beserta tabel dan relasi akademik. |
| `test/` | Direktori pengujian; saat ini hanya berisi `__init__.py`, belum ada test otomatis di dalamnya. |
| File `__init__.py` lainnya | Menandai direktori aplikasi sebagai package Python; sebagian besar tidak berisi implementasi fitur. |

## Persyaratan Instalasi

- Python 3 dan pip. Versi minimum Python tidak ditetapkan oleh repository.
- Server MySQL atau MariaDB yang berjalan.
- Akun database dengan izin membuat database dan tabel.
- Klien MySQL/MariaDB atau phpMyAdmin untuk mengimpor skema.
- Terminal untuk menjalankan aplikasi.

## Instalasi dan Konfigurasi Database

1. Clone repository dan masuk ke direktori proyek:

   ```bash
   git clone https://github.com/Dyx4e-Dev/siakad-mini-1.git
   cd siakad-mini-1
   ```

2. Buat dan aktifkan virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   Linux/macOS:

   ```bash
   source .venv/bin/activate
   ```

3. Instal dependensi:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Buat `.env` dari file contoh:

   Windows PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

   Linux/macOS:

   ```bash
   cp .env.example .env
   ```

   Atur nilai sesuai server database:

   ```dotenv
   DB_HOST=localhost
   DB_PORT=3306
   DB_NAME=mini_siakad
   DB_USER=root
   DB_PASSWORD=
   ```

   `DB_NAME` harus sesuai dengan nama database pada skema. Isi `DB_PASSWORD` jika akun database menggunakan password. Jangan commit `.env`; file tersebut sudah dikecualikan oleh `.gitignore`.

5. Pastikan server MySQL/MariaDB berjalan, lalu impor `database/schema.sql`.

   Linux/macOS atau Command Prompt:

   ```bash
   mysql -u root -p < database/schema.sql
   ```

   Windows PowerShell:

   ```powershell
   Get-Content .\database\schema.sql | mysql -u root -p
   ```

   Masukkan password database ketika diminta. Sesuaikan nama pengguna/host jika tidak menggunakan `root` di `localhost`. Alternatifnya, impor file tersebut melalui phpMyAdmin. Skema membuat database `mini_siakad` dan tabel menggunakan `IF NOT EXISTS`; skema tidak menghapus database atau tabel yang sudah ada.

## Menjalankan Aplikasi

Setelah virtual environment aktif, database disiapkan, dan `.env` dikonfigurasi, jalankan dari root proyek:

```bash
python -m app.main
```

Aplikasi akan meminta username dan password, lalu menampilkan dashboard berdasarkan role akun.

## Role dan Hak Akses

Role yang diterima sistem adalah `admin`, `dosen`, dan `mahasiswa`.

| Role | Hak akses yang tersedia |
| --- | --- |
| `admin` | Login ke dashboard dan membuat akun dosen atau mahasiswa. Pembuatan admin pertama dilakukan melalui `create_admin.py`. |
| `dosen` | Login dan melihat dashboard dosen. Menu akademik yang tersedia masih placeholder. |
| `mahasiswa` | Login dan melihat dashboard mahasiswa. Menu akademik yang tersedia masih placeholder. |

Pembuatan pengguna oleh aplikasi hanya mengizinkan role `dosen` dan `mahasiswa`, dilakukan setelah pemeriksaan role admin. Repository tidak menyediakan akun atau password default.

Untuk membuat admin pertama:

```bash
python create_admin.py
```

Skrip meminta username, nama, password, dan konfirmasi password. Password minimal 8 karakter. Untuk mengganti password admin, jalankan `python reset_admin.py`.

## Testing

Skrip pemeriksaan database dapat dijalankan secara langsung:

```bash
python test_conection.py
```

`pytest` tersedia di `requirements.txt`. Perintah `pytest` dapat menemukan `test_conection.py`, tetapi fungsi `test_connection()` hanya mencetak status dan tidak menggunakan assertion. Karena itu hasil pytest bukan validasi otomatis yang memadai untuk memastikan koneksi berhasil. Direktori `test/` belum berisi test otomatis.

## Kontribusi: Git dan Pull Request

1. Buat branch fitur atau perbaikan dari branch utama terbaru, misalnya `feature/nama-fitur` atau `fix/nama-perbaikan`.
2. Jaga perubahan tetap terfokus dan jangan sertakan `.env`, kredensial, atau virtual environment.
3. Buat commit dengan pesan yang menjelaskan perubahan, misalnya `Menambahkan fitur login & logout`.
4. Jalankan pemeriksaan yang relevan dan cantumkan hasilnya.
5. Ajukan Pull Request dengan ringkasan perubahan dan langkah pengujian.
6. Minta code review dan tanggapi masukan sebelum Pull Request digabungkan.

Workflow ini merupakan panduan kontribusi; aturan branch atau pipeline khusus tidak didefinisikan di repository.
