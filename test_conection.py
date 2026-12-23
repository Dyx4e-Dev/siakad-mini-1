
from app.core.database import get_connection


def test_connection():
    print("=" * 50)
    print("             TEST DATABASE SIAKAD")
    print("=" * 50)

    connection = get_connection()

    if connection and connection.is_connected():
        cursor = connection.cursor()

        # Informasi database
        cursor.execute("SELECT DATABASE(), VERSION()")
        database, version = cursor.fetchone()

        print(f"STATUS   : KONEKSI BERHASIL")
        print(f"DATABASE : {database}")
        print(f"MYSQL    : {version}")

        # Mengambil daftar tabel
        print("\n" + "=" * 50)
        print("              DAFTAR TABEL")
        print("=" * 50)

        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        if tables:
            print(f"{'NO':<5} {'NAMA TABEL':<30}")
            print("-" * 50)

            for number, table in enumerate(tables, start=1):
                print(f"{number:<5} {table[0]:<30}")

            print("-" * 50)
            print(f"Total tabel: {len(tables)}")

        else:
            print("Belum ada tabel di database.")

        cursor.close()
        connection.close()

        print("\nKoneksi database berhasil ditutup.")

    else:
        print("STATUS : KONEKSI GAGAL")
        print("Periksa konfigurasi .env dan MySQL.")

    print("=" * 50)


if __name__ == "__main__":
    test_connection()
