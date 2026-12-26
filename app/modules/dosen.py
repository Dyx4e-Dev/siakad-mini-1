from rich.console import Console
from rich.prompt import Prompt

from app.core.database import get_connection
from app.services.access_control import require_role

console = Console()


def dosen_menu():
    if not require_role("dosen"):
        return

    while True:
        console.print("\n[bold cyan]MENU DOSEN[/bold cyan]")
        console.print("1. Lihat daftar kelas / mata kuliah")
        console.print("2. Lihat mahasiswa di kelas")
        console.print("0. Kembali")

        pilihan = Prompt.ask("Pilih menu", choices=["1", "2", "0"], default="0")

        if pilihan == "1":
            lihat_kelas()
        elif pilihan == "2":
            lihat_mahasiswa_kelas()
        elif pilihan == "0":
            break


def lihat_kelas():
    if not require_role("dosen"):
        return

    conn = get_connection()
    try:
        # TODO: sesuaikan nama tabel & kolom dengan skema di folder database/
        console.print("[yellow]Fitur lihat kelas belum dihubungkan ke tabel.[/yellow]")
    finally:
        conn.close()


def lihat_mahasiswa_kelas():
    if not require_role("dosen"):
        return

    kode_mk = Prompt.ask("Masukkan kode mata kuliah").strip()
    if not kode_mk:
        console.print("[red]Kode mata kuliah wajib diisi.[/red]")
        return

    conn = get_connection()
    try:
       cursor = conn.cursor(dictionary=True)
        query = """
            SELECT
                krs.id AS krs_id,
                krs.mahasiswa_id,
                kk.kode_kelas,
                kk.nama_kelas,
                mk.kode_mk,
                mk.nama_mk,
                krs.status,
                n.nilai_akhir,
                n.nilai_huruf
            FROM krs
            JOIN kelas_kuliah kk ON krs.kelas_id = kk.id
            JOIN mata_kuliah mk ON kk.mata_kuliah_id = mk.id
            LEFT JOIN nilai n ON n.krs_id = krs.id
            WHERE mk.kode_mk = %s
              AND krs.status = 'diambil'
            ORDER BY kk.nama_kelas, krs.mahasiswa_id
        """
        cursor.execute(query, (kode_mk,))
        rows = cursor.fetchall()

        if not rows:
            console.print(f"[yellow]Tidak ada mahasiswa aktif untuk kode MK '{kode_mk}'.")
            return

      for row in rows:
            console.print(
                f"{row['kode_kelas']} | MHS ID: {row['mahasiswa_id']} | "
                f"Status: {row['status']} | Nilai: {row['nilai_akhir'] or '-'}"
            )