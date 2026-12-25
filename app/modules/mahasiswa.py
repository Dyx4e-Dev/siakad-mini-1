
from dbm import error
from multiprocessing import connection
from app.core.database import get_connection
from app.core.security import hash_password
from app.models import mahasiswa
from app.services.access_control import require_role
from rich.console import Console
from rich.table import Table
from app.utils.helpers import input_tahun, input_tidak_boleh_kosong
from rich.prompt import Prompt

console = Console()
table = Table()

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