
from app.core.database import get_connection
from app.auth.session import session
from app.models.mahasiswa import Mahasiswa
from app.services.access_control import require_role
from app.utils.helpers import input_tahun, input_tidak_boleh_kosong
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

console = Console()


def tampilkan_daftar_mahasiswa(cursor):
    cursor.execute("""
        SELECT
            id,
            nim,
            nama,
            prodi,
            angkatan
        FROM mahasiswa
        ORDER BY id
    """)

    mahasiswa = cursor.fetchall()

    if not mahasiswa:
        console.print("[yellow]Belum ada data mahasiswa.[/yellow]")
        return False

    table = Table(
        title="[bold cyan]DAFTAR MAHASISWA[/bold cyan]",
        border_style="cyan",
        show_lines=True
    )

    table.add_column("ID", justify="center", style="cyan", no_wrap=True)
    table.add_column("NIM", style="green")
    table.add_column("Nama", style="white")
    table.add_column("Program Studi", style="magenta")
    table.add_column("Angkatan", justify="center", style="yellow")

    for mhs in mahasiswa:
        table.add_row(
            str(mhs["id"]),
            mhs["nim"],
            mhs["nama"],
            mhs["prodi"],
            str(mhs["angkatan"])
        )

    console.print(table)
    return True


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


def list_mahasiswa():
    if not require_role("admin"):
        return

    connection = get_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor(dictionary=True)
        tampilkan_daftar_mahasiswa(cursor)

    except Exception as error:
        console.print(f"[red]{error}[/red]")

    finally:
        connection.close()


def update_mahasiswa():
    if not require_role("admin"):
        return

    connection = get_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor(dictionary=True)

        if not tampilkan_daftar_mahasiswa(cursor):
            return

        id_mahasiswa = Prompt.ask("Masukkan ID Mahasiswa yang akan diubah")

        cursor.execute("""
            SELECT
                id,
                nim,
                nama,
                prodi,
                angkatan
            FROM mahasiswa
            WHERE id = %s
        """, (id_mahasiswa,))

        mahasiswa = cursor.fetchone()

        if mahasiswa is None:
            console.print("[red]Data mahasiswa tidak ditemukan.[/red]")
            return

        console.print("\n[bold cyan]DATA MAHASASISWA[/bold cyan]")
        console.print(f"ID        : {mahasiswa['id']}")
        console.print(f"NIM       : {mahasiswa['nim']}")
        console.print(f"Nama      : {mahasiswa['nama']}")
        console.print(f"Prodi     : {mahasiswa['prodi']}")
        console.print(f"Angkatan  : {mahasiswa['angkatan']}")

        console.print("\n[bold cyan]UBAH DATA MAHASISWA[/bold cyan]")
        nama_baru = input_tidak_boleh_kosong(
            "Masukkan Nama baru",
            mahasiswa["nama"]
        )

        prodi_baru = input_tidak_boleh_kosong(
            "Masukkan Prodi baru",
            mahasiswa["prodi"]
        )

        angkatan_baru = input_tahun(
            "Masukkan Angkatan baru",
            mahasiswa["angkatan"]
        )

        if (
            nama_baru == mahasiswa["nama"]
            and prodi_baru == mahasiswa["prodi"]
            and angkatan_baru == mahasiswa["angkatan"]
        ):
            console.print("[yellow]Tidak ada perubahan data.[/yellow]")
            return

        konfirmasi = Prompt.ask(
            "Simpan perubahan? (y/n)",
            choices=["y", "n"],
            default="y"
        )

        if konfirmasi == "n":
            console.print("[yellow]Perubahan dibatalkan.[/yellow]")
            return

        cursor.execute("""
            UPDATE mahasiswa
            SET nama = %s, prodi = %s, angkatan = %s
            WHERE id = %s
        """, (nama_baru, prodi_baru, angkatan_baru, id_mahasiswa))

        connection.commit()
        console.print("[green]Data mahasiswa berhasil diubah.[/green]")

    except Exception as error:
        console.print(f"[red]Terjadi kesalahan: {error}[/red]")

    finally:
        connection.close()


def delete_mahasiswa():
    if not require_role("admin"):
        return

    connection = get_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor(dictionary=True)

        if not tampilkan_daftar_mahasiswa(cursor):
            return

        id_mahasiswa = Prompt.ask(
            "Masukkan ID Mahasiswa yang akan dihapus"
        )

        cursor.execute("""
            SELECT
                id,
                nim,
                nama,
                prodi,
                angkatan
            FROM mahasiswa
            WHERE id = %s
        """, (id_mahasiswa,))

        mahasiswa = cursor.fetchone()

        if mahasiswa is None:
            console.print("[red]Data mahasiswa tidak ditemukan.[/red]")
            return

        console.print("\n[bold cyan]DATA MAHASASISWA[/bold cyan]")
        console.print(f"ID        : {mahasiswa['id']}")
        console.print(f"NIM       : {mahasiswa['nim']}")
        console.print(f"Nama      : {mahasiswa['nama']}")
        console.print(f"Prodi     : {mahasiswa['prodi']}")
        console.print(f"Angkatan  : {mahasiswa['angkatan']}")

        konfirmasi = Prompt.ask(
            "Yakin ingin menghapus data ini? (y/n)",
            choices=["y", "n"],
            default="n"
        )

        if konfirmasi == "n":
            console.print("[yellow]Penghapusan dibatalkan.[/yellow]")
            return

        cursor.execute("""
            DELETE FROM mahasiswa
            WHERE id = %s
        """, (id_mahasiswa,))

        connection.commit()
        console.print("[green]Data mahasiswa berhasil dihapus.[/green]")

    except Exception as error:
        console.print(f"[red]{error}[/red]")

    finally:
        connection.close()
