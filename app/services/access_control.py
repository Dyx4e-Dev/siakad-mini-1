
from app.auth.session import session
from rich.console import Console

console = Console()


def has_role(*allowed_roles):
    user = session.get_user()

    if not user:
        return False

    return user["role"] in allowed_roles


def require_role(*allowed_roles):
    if not session.is_authenticated():
        console.print("[red]Silakan login terlebih dahulu.[/red]")
        return False

    if not has_role(*allowed_roles):
        console.print(
            "[bold red]Akses ditolak![/bold red] "
            "Kamu tidak memiliki izin untuk melakukan tindakan ini."
        )
        return False

    return True
