
from app.core.database import get_connection
from app.auth.session import session
from app.models.mahasiswa import Mahasiswa
from rich.console import Console
from rich.table import Table

console = Console()


def lihat_profil():
    user = session.get_user()

    connection = get_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT nim, nama, prodi, angkatan
            FROM mahasiswa
            WHERE user_id = %s
        """

        cursor.execute(query, (user["id"],))
        data = cursor.fetchone()

        if data is None:
            console.print("[red]Data mahasiswa tidak ditemukan.[/red]")
            return

        mahasiswa = Mahasiswa(
            data["nim"],
            data["nama"],
            data["prodi"],
            data["angkatan"]
        )

        profil = mahasiswa.tampilkan_info()

        table = Table(
            title="PROFIL MAHASISWA",
            border_style="cyan"
        )

        table.add_column("Keterangan", style="cyan")
        table.add_column("Informasi", style="white")

        table.add_row("NIM", str(profil["nim"]))
        table.add_row("Nama", profil["nama"])
        table.add_row("Program Studi", profil["prodi"])
        table.add_row("Angkatan", str(profil["angkatan"]))

        console.print(table)

    except Exception as error:
        console.print(f"[red]Terjadi kesalahan: {error}[/red]")

    finally:
        connection.close()
        


def lihat_mata_kuliah():
    connection = get_connection()

    if connection is None:
        console.print("[red]Database tidak dapat dihubungkan.[/red]")
        return

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                kk.kode_kelas,
                kk.semester,
                kk.tahun_ajaran,
                kk.kapasitas,
                d.nama AS nama_dosen
            FROM kelas_kuliah kk
            JOIN mata_kuliah mk
                ON kk.mata_kuliah_id = mk.id
            JOIN dosen d
                ON kk.dosen_id = d.id
            ORDER BY mk.nama_mk, kk.kode_kelas
        """

        cursor.execute(query)
        data_kelas = cursor.fetchall()

        if not data_kelas:
            console.print(
                "[yellow]Belum ada mata kuliah atau kelas yang tersedia.[/yellow]"
            )
            return

        table = Table(
            title="DAFTAR MATA KULIAH DAN KELAS",
            border_style="cyan"
        )

        table.add_column("Kode MK", style="cyan")
        table.add_column("Mata Kuliah")
        table.add_column("SKS", justify="center")
        table.add_column("Kelas", justify="center")
        table.add_column("Dosen")
        table.add_column("Semester")
        table.add_column("Tahun Ajaran")
        table.add_column("Kapasitas", justify="center")

        for data in data_kelas:
            table.add_row(
                str(data["kode_mk"]),
                str(data["nama_mk"]),
                str(data["sks"]),
                str(data["kode_kelas"]),
                str(data["nama_dosen"]),
                str(data["semester"]),
                str(data["tahun_ajaran"]),
                str(data["kapasitas"])
            )

        console.print(table)

    except Exception as error:
        console.print(f"[red]Terjadi kesalahan: {error}[/red]")

    finally:
        connection.close()

