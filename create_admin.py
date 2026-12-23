
from app.core.database import get_connection
from app.core.security import hash_password
from rich.console import Console
from rich.prompt import Prompt

console = Console()


def create_first_admin():
    connection = get_connection()

    if connection is None:
        console.print("[red]Koneksi database gagal.[/red]")
        return

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM users WHERE role = 'admin'"
        )

        admin_count = cursor.fetchone()[0]

        if admin_count > 0:
            console.print(
                "[yellow]Admin sudah tersedia. "
                "Gunakan menu admin untuk pengelolaan akun.[/yellow]"
            )
            return

        console.print("[bold cyan]BUAT ADMIN PERTAMA[/bold cyan]")

        username = Prompt.ask("Username")
        nama = Prompt.ask("Nama administrator")
        password = Prompt.ask("Password", password=True)
        confirmation = Prompt.ask(
            "Konfirmasi password",
            password=True
        )

        if not username.strip() or not nama.strip():
            console.print("[red]Data tidak boleh kosong.[/red]")
            return

        if password != confirmation:
            console.print("[red]Password tidak cocok.[/red]")
            return

        if len(password) < 8:
            console.print("[red]Password minimal 8 karakter.[/red]")
            return

        cursor.execute(
            """
            INSERT INTO users
            (username, password_hash, role, nama)
            VALUES (%s, %s, 'admin', %s)
            """,
            (username, hash_password(password), nama)
        )

        connection.commit()

        console.print(
            "[green]Admin pertama berhasil dibuat.[/green]"
        )

    except Exception as error:
        connection.rollback()
        console.print(f"[red]Gagal membuat admin: {error}[/red]")

    finally:
        connection.close()


if __name__ == "__main__":
    create_first_admin()
