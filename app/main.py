
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt

from app.auth.login import login, logout
from app.auth.session import session
from app.modules.admin import create_user
from app.modules.mahasiswa import lihat_profil, lihat_mata_kuliah
from app.modules.mahasiswa import (
    list_mahasiswa,
    update_mahasiswa,
    delete_mahasiswa
)
from app.modules.krs import pengisian_krs, lihat_krs_saya, jadwal_perkuliahan
from app.modules.nilai import lihat_nilai, transkrip_nilai



console = Console()


def tampilkan_header():
    console.clear()

    console.print(
        Panel(
            "[bold cyan]SISTEM INFORMASI AKADEMIK[/bold cyan]\n"
            "[white]SIAKAD CLI[/white]",
            border_style="cyan",
            padding=(1, 4)
        )
    )


def halaman_login():
    tampilkan_header()

    console.print("[bold cyan]LOGIN PENGGUNA[/bold cyan]\n")

    username = Prompt.ask("Username")
    password = Prompt.ask("Password", password=True)

    success, message = login(username, password)

    if success:
        console.print(f"\n[green]{message}[/green]")
        return True

    console.print(f"\n[red]{message}[/red]")
    Prompt.ask("Tekan Enter untuk kembali", default="")
    return False


def tampilkan_menu_admin():
    table = Table(title="DASHBOARD ADMIN")
    table.add_column("No", justify="center")
    table.add_column("Menu")

    table.add_row("1", "Buat Akun Pengguna")
    table.add_row("2", "Lihat Data Mahasiswa")
    table.add_row("3", "Ubah Data Mahasiswa")
    table.add_row("4", "Hapus Data Mahasiswa")
    table.add_row("0", "Logout")

    console.print(table)


def dashboard_admin():
    while session.is_authenticated():
        tampilkan_header()

        user = session.get_user()

        console.print(
            f"Selamat datang, [bold]{user['nama']}[/bold]"
        )
        console.print("[cyan]Role: ADMIN[/cyan]\n")

        tampilkan_menu_admin()

        pilihan = Prompt.ask("Pilih menu")

        if pilihan == "1":
            create_user()
            Prompt.ask("\nTekan Enter untuk kembali", default="")

        elif pilihan == "2":
            list_mahasiswa()
            Prompt.ask("\nTekan Enter untuk kembali", default="")

        elif pilihan == "3":
            update_mahasiswa()
            Prompt.ask("\nTekan Enter untuk kembali", default="")

        elif pilihan == "4":
            delete_mahasiswa()
            Prompt.ask("\nTekan Enter untuk kembali", default="")

        elif pilihan == "0":
            logout()
            break

        else:
            console.print("[red]Pilihan tidak valid.[/red]")
            Prompt.ask("Tekan Enter untuk kembali", default="")


def dashboard_dosen():
    while session.is_authenticated():
        tampilkan_header()

        user = session.get_user()

        console.print(
            f"Selamat datang, [bold]{user['nama']}[/bold]"
        )
        console.print("[cyan]Role: DOSEN[/cyan]\n")

        console.print("[yellow]Dashboard Dosen[/yellow]")
        console.print("1. Jadwal Mengajar")
        console.print("2. Data Mahasiswa")
        console.print("3. Input Nilai")
        console.print("0. Logout")

        pilihan = Prompt.ask("Pilih menu")

        if pilihan == "0":
            logout()
            break

        console.print("[yellow]Fitur belum tersedia.[/yellow]")
        Prompt.ask("Tekan Enter untuk kembali", default="")




def dashboard_mahasiswa():
    while session.is_authenticated():
        tampilkan_header()
        user = session.get_user()

        console.print(f"Selamat datang, [bold]{user['nama']}[/bold]")
        console.print("[cyan]Role: MAHASISWA[/cyan]\n")
        console.print("[yellow]Dashboard Mahasiswa[/yellow]")

        console.print("1. Profil Mahasiswa")
        console.print("2. Lihat Mata Kuliah")
        console.print("3. Pengisian KRS")
        console.print("4. Lihat KRS Saya")
        console.print("5. Jadwal Perkuliahan")
        console.print("6. Lihat Nilai")
        console.print("7. Transkrip Nilai")
        console.print("0. Logout")

        pilihan = Prompt.ask("Pilih menu")

        if pilihan == "1":
            lihat_profil()
            Prompt.ask("\nTekan Enter untuk kembali", default="")
            
        elif pilihan == "2":
            lihat_mata_kuliah()
            Prompt.ask("\nTekan Enter untuk kembali", default="")
        
        elif pilihan == "3":
            pengisian_krs()
            Prompt.ask("\nTekan Enter untuk kembali", default="")
            
        elif pilihan == "4":
            lihat_krs_saya()
            Prompt.ask("\nTekan Enter untuk kembali", default="")
            
        elif pilihan == "5":
            jadwal_perkuliahan()
            Prompt.ask("\nTekan Enter untuk kembali", default="")
            
        elif pilihan == "6":
            lihat_nilai()
            Prompt.ask("\nTekan Enter untuk kembali", default="")
            
        elif pilihan == "7":
            transkrip_nilai()
            Prompt.ask("\nTekan Enter untuk kembali", default="")
                    
        elif pilihan == "0":
                    logout()
                    break

        else:
            console.print("[yellow]Fitur belum tersedia.[/yellow]")
            Prompt.ask("Tekan Enter untuk kembali", default="")


def main():
    while True:
        if not session.is_authenticated():
            if not halaman_login():
                continue

        user = session.get_user()

        if user["role"] == "admin":
            dashboard_admin()

        elif user["role"] == "dosen":
            dashboard_dosen()

        elif user["role"] == "mahasiswa":
            dashboard_mahasiswa()

        else:
            console.print("[red]Role pengguna tidak dikenali.[/red]")
            logout()


if __name__ == "__main__":
    main()
