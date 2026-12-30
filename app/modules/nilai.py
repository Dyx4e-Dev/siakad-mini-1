from app.core.database import get_connection
from app.auth.session import session
from rich.console import Console
from rich.table import Table

console = Console()


def lihat_nilai():
    user = session.get_user()

    connection = get_connection()

    if connection is None:
        return

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                kk.kode_kelas,
                n.kehadiran,
                n.tugas,
                n.uts,
                n.uas,
                n.nilai_akhir,
                n.nilai_huruf
            FROM nilai n
            JOIN krs k ON n.krs_id = k.id
            JOIN mahasiswa m ON k.mahasiswa_id = m.id
            JOIN kelas_kuliah kk ON k.kelas_id = kk.id
            JOIN mata_kuliah mk ON kk.mata_kuliah_id = mk.id
            WHERE m.user_id = %s
            AND k.status = 'diambil'
            ORDER BY mk.kode_mk
        """

        cursor.execute(query, (user["id"],))
        data = cursor.fetchall()

        if not data:
            console.print("[yellow]Belum ada nilai yang tersedia.[/yellow]")
            return

        table = Table(title="Daftar Nilai Mahasiswa")

        table.add_column("Kode MK")
        table.add_column("Mata Kuliah")
        table.add_column("SKS", justify="center")
        table.add_column("Kelas")
        table.add_column("Kehadiran", justify="center")
        table.add_column("Tugas", justify="center")
        table.add_column("UTS", justify="center")
        table.add_column("UAS", justify="center")
        table.add_column("Nilai Akhir", justify="center")
        table.add_column("Huruf", justify="center")

        for row in data:
            table.add_row(
                row["kode_mk"],
                row["nama_mk"],
                str(row["sks"]),
                row["kode_kelas"],
                str(row["kehadiran"]),
                str(row["tugas"]),
                str(row["uts"]),
                str(row["uas"]),
                str(row["nilai_akhir"]),
                row["nilai_huruf"]
            )

        console.print(table)

    except Exception as e:
        console.print(f"[red]Terjadi kesalahan: {e}[/red]")

    finally:
        cursor.close()
        connection.close()
        
def transkrip_nilai():
    user = session.get_user()
    connection = get_connection()

    if connection is None:
        return

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                n.nilai_akhir,
                n.nilai_huruf
            FROM nilai n
            JOIN krs k ON n.krs_id = k.id
            JOIN mahasiswa m ON k.mahasiswa_id = m.id
            JOIN kelas_kuliah kk ON k.kelas_id = kk.id
            JOIN mata_kuliah mk ON kk.mata_kuliah_id = mk.id
            WHERE m.user_id = %s
            AND k.status = 'diambil'
            ORDER BY mk.kode_mk
        """

        cursor.execute(query, (user["id"],))
        data = cursor.fetchall()

        if not data:
            console.print("[yellow]Belum ada data transkrip nilai.[/yellow]")
            return

        bobot_nilai = {
            "A": 4.0,
            "B": 3.0,
            "C": 2.0,
            "D": 1.0,
            "E": 0.0
        }

        table = Table(title="Transkrip Nilai Mahasiswa")
        table.add_column("Kode MK")
        table.add_column("Mata Kuliah")
        table.add_column("SKS", justify="center")
        table.add_column("Nilai Akhir", justify="center")
        table.add_column("Nilai Huruf", justify="center")

        total_sks = 0
        total_mutu = 0

        for row in data:
            sks = row["sks"]
            nilai_huruf = row["nilai_huruf"]

            bobot = bobot_nilai.get(nilai_huruf, 0)

            total_sks += sks
            total_mutu += sks * bobot

            table.add_row(
                row["kode_mk"],
                row["nama_mk"],
                str(sks),
                str(row["nilai_akhir"]),
                nilai_huruf
            )

        ipk = total_mutu / total_sks if total_sks > 0 else 0

        console.print(table)
        console.print(f"\nTotal SKS : {total_sks}")
        console.print(f"IPK       : {ipk:.2f}")

    except Exception as e:
        console.print(f"[red]Terjadi kesalahan: {e}[/red]")

    finally:
        if cursor:
            cursor.close()
        connection.close()