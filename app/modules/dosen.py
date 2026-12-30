from rich.console import Console
from rich.prompt import Prompt

from app.core.database import get_connection
from app.services.access_control import require_role
from app.auth.session import session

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

    user = session.get_user()
    if not user or "id" not in user:
        console.print("[red]Data sesi dosen tidak ditemukan.[/red]")
        return

    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT id, nidn, nama, prodi FROM dosen WHERE user_id = %s",
            (user["id"],),
        )
        dosen = cursor.fetchone()
        if not dosen:
            console.print("[yellow]Profil dosen belum terdaftar.[/yellow]")
            return

        query = """
            SELECT
                kk.id,
                kk.kode_kelas,
                kk.nama_kelas,
                kk.semester,
                kk.tahun_ajaran,
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                j.hari,
                j.jam_mulai,
                j.jam_selesai,
                j.ruangan
            FROM kelas_kuliah kk
            JOIN mata_kuliah mk ON kk.mata_kuliah_id = mk.id
            LEFT JOIN jadwal j ON j.kelas_id = kk.id
            WHERE kk.dosen_id = %s
            ORDER BY kk.tahun_ajaran DESC, kk.semester, kk.kode_kelas, j.hari, j.jam_mulai
        """
        cursor.execute(query, (dosen["id"],))
        rows = cursor.fetchall()

        if not rows:
            console.print("[yellow]Belum ada kelas yang diampu.[/yellow]")
            return

        for row in rows:
            jadwal_txt = (
                f"{row['hari']} {row['jam_mulai']}-{row['jam_selesai']} ({row['ruangan']})"
                if row["hari"]
                else "Jadwal belum diatur"
            )
            console.print(
                f"{row['kode_kelas']} | {row['kode_mk']} - {row['nama_mk']} ({row['sks']} SKS) | {jadwal_txt}"
            )
    finally:
        conn.close()


def lihat_mahasiswa_kelas():
    if not require_role("dosen"):
        return

    user = session.get_user()
    if not user or "id" not in user:
        console.print("[red]Data sesi dosen tidak ditemukan.[/red]")
        return

    kode_mk = Prompt.ask("Masukkan kode mata kuliah").strip().upper()
    if not kode_mk:
        console.print("[red]Kode mata kuliah wajib diisi.[/red]")
        return

    conn = get_connection()
    cursor = None
    try:
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT id FROM dosen WHERE user_id = %s",
            (user["id"],),
        )
        dosen = cursor.fetchone()
        if not dosen:
            console.print("[yellow]Profil dosen belum terdaftar.[/yellow]")
            return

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
              AND kk.dosen_id = %s
              AND krs.status = 'diambil'
            ORDER BY kk.nama_kelas, krs.mahasiswa_id
        """
        cursor.execute(query, (kode_mk, dosen["id"]))
        rows = cursor.fetchall()

        if not rows:
            console.print(
                f"[yellow]Tidak ada mahasiswa aktif untuk kode MK '{kode_mk}'.[/yellow]"
            )
            return

        for row in rows:
            nilai = row["nilai_akhir"] if row["nilai_akhir"] is not None else "-"
            console.print(
                f"{row['kode_kelas']} | MHS ID: {row['mahasiswa_id']} | "
                f"Status: {row['status']} | Nilai: {nilai}"
            )
    except Exception as exc:
        console.print(f"[red]Gagal memuat data mahasiswa kelas: {exc}[/red]")
    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None:
            conn.close()
