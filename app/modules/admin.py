
from app.core.database import get_connection
from app.core.security import hash_password
from app.services.access_control import require_role
from rich.console import Console
from rich.prompt import Prompt


console = Console()


def create_user():
    if not require_role("admin"):
        return

    console.print("\n[bold cyan]BUAT AKUN PENGGUNA[/bold cyan]")

    username = Prompt.ask("Username")
    nama = Prompt.ask("Nama lengkap")

    role = Prompt.ask(
        "Role",
        choices=["mahasiswa", "dosen"],
        default="mahasiswa"
    )

    password = Prompt.ask("Password", password=True)
    confirmation = Prompt.ask("Konfirmasi password", password=True)

    if not username.strip() or not nama.strip():
        console.print("[red]Username dan nama wajib diisi.[/red]")
        return

    if password != confirmation:
        console.print("[red]Konfirmasi password tidak cocok.[/red]")
        return

    if len(password) < 8:
        console.print("[red]Password minimal 8 karakter.[/red]")
        return

    connection = get_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor()

        password_hash = hash_password(password)

        cursor.execute(
            """
            INSERT INTO users (username, password_hash, role, nama)
            VALUES (%s, %s, %s, %s)
            """,
            (username, password_hash, role, nama)
        )

        user_id = cursor.lastrowid

        if role == "mahasiswa":
            nim = Prompt.ask("NIM")
            prodi = Prompt.ask("Program Studi")
            angkatan = Prompt.ask("Tahun Angkatan")

            cursor.execute(
                """
                INSERT INTO mahasiswa
                (user_id, nim, nama, prodi, angkatan)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (user_id, nim, nama, prodi, angkatan)
            )

        elif role == "dosen":
            nidn = Prompt.ask("NIDN")
            prodi = Prompt.ask("Program Studi")

            cursor.execute(
                """
                INSERT INTO dosen
                (user_id, nidn, nama, prodi)
                VALUES (%s, %s, %s, %s)
                """,
                (user_id, nidn, nama, prodi)
            )

        connection.commit()

        console.print(
            f"\n[green]Akun {role} berhasil dibuat.[/green]"
        )

    except Exception as error:
        connection.rollback()
        console.print(f"\n[red]Gagal membuat akun: {error}[/red]")

    finally:
        connection.close()
