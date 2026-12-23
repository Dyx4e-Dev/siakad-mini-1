from app.core.database import get_connection
from app.core.security import hash_password
from rich.console import Console
from rich.prompt import Prompt

console = Console()

def reset_admin():
    connection = get_connection()

    if connection is None:
        console.print("[red]Koneksi database gagal[/red]")
        return

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT id, username, nama
            FROM users
            WHERE role = 'admin'
        """)

        admins = cursor.fetchall()

        if not admins:
            console.print("[red]Akun admin tidak ditemukan[/red]")
            return

        console.print("\n[bold]DAFTAR ADMIN[/bold]")

        for admin in admins:
            console.print(
                f"ID: {admin['id']} | Username: {admin['username']} "
                f"| Nama: {admin['nama']}"
            )

        username = Prompt.ask("\nUsername admin yang ingin direset")

        password = Prompt.ask("Password baru", password=True)
        confirm = Prompt.ask("Konfirmasi password", password=True)

        if len(password) < 8:
            console.print("[red]Password minimal 8 karakter[/red]")
            return

        if password != confirm:
            console.print("[red]Konfirmasi password tidak cocok[/red]")
            return

        cursor.execute("""
            UPDATE users
            SET password_hash = %s
            WHERE username = %s AND role = 'admin'
        """, (hash_password(password), username))

        if cursor.rowcount == 0:
            console.print("[red]Username admin tidak ditemukan[/red]")
            return

        connection.commit()
        console.print("[green]Password admin berhasil direset[/green]")

    except Exception as error:
        connection.rollback()
        console.print(f"[red]Terjadi kesalahan: {error}[/red]")

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    reset_admin()