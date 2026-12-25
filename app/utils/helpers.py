from rich.console import Console
from rich.prompt import Prompt

console = Console()


def input_tidak_boleh_kosong(pesan, default):
    while True:
        nilai = Prompt.ask(pesan, default=default)

        if nilai.strip():
            return nilai

        console.print("[red]Input tidak boleh kosong.[/red]")


def input_tahun(pesan, default, minimum=2000, maksimum=2100):
    while True:
        tahun = Prompt.ask(pesan, default=str(default))

        if not tahun.isdigit():
            console.print("[red]Input harus berupa angka.[/red]")
            continue

        tahun = int(tahun)

        if tahun < minimum or tahun > maksimum:
            console.print(
                f"[red]Tahun harus antara {minimum} dan {maksimum}.[/red]"
            )
            continue

        return tahun