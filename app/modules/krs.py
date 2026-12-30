
from app.core.database import get_connection
from app.auth.session import session
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

console = Console()


def pengisian_krs():
    user = session.get_user()

    if user is None:
        return

    connection = get_connection()

    if connection is None:
        console.print("[red]Database tidak dapat dihubungkan.[/red]")
        return

    try:
        cursor = connection.cursor(dictionary=True)

        # Mengambil ID mahasiswa berdasarkan akun yang sedang login.
        cursor.execute(
            "SELECT id FROM mahasiswa WHERE user_id = %s",
            (user["id"],)
        )
        mahasiswa = cursor.fetchone()

        if mahasiswa is None:
            console.print("[red]Data mahasiswa tidak ditemukan.[/red]")
            return

        mahasiswa_id = mahasiswa["id"]

        # Mengambil daftar kelas dan jumlah mahasiswa yang sudah mengambilnya.
        query = """
            SELECT
                kk.id AS kelas_id,
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                kk.kode_kelas,
                d.nama AS nama_dosen,
                kk.semester,
                kk.tahun_ajaran,
                kk.kapasitas,
                COUNT(k.id) AS jumlah_peserta
            FROM kelas_kuliah kk
            JOIN mata_kuliah mk
                ON kk.mata_kuliah_id = mk.id
            JOIN dosen d
                ON kk.dosen_id = d.id
            LEFT JOIN krs k
                ON kk.id = k.kelas_id
                AND k.status = 'diambil'
            GROUP BY
                kk.id,
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                kk.kode_kelas,
                d.nama,
                kk.semester,
                kk.tahun_ajaran,
                kk.kapasitas
            ORDER BY mk.nama_mk, kk.kode_kelas
        """

        cursor.execute(query)
        daftar_kelas = cursor.fetchall()

        if not daftar_kelas:
            console.print(
                "[yellow]Belum ada kelas yang tersedia.[/yellow]"
            )
            return

        # Menampilkan daftar kelas.
        table = Table(
            title="DAFTAR KELAS UNTUK PENGISIAN KRS",
            border_style="cyan"
        )

        table.add_column("ID", justify="center")
        table.add_column("Kode MK")
        table.add_column("Mata Kuliah")
        table.add_column("SKS", justify="center")
        table.add_column("Kelas", justify="center")
        table.add_column("Dosen")
        table.add_column("Kapasitas", justify="center")

        for data in daftar_kelas:
            kapasitas = (
                f"{data['jumlah_peserta']}/{data['kapasitas']}"
            )

            table.add_row(
                str(data["kelas_id"]),
                data["kode_mk"],
                data["nama_mk"],
                str(data["sks"]),
                data["kode_kelas"],
                data["nama_dosen"],
                kapasitas
            )

        console.print(table)

        pilihan = Prompt.ask(
            "\nMasukkan ID kelas yang ingin diambil"
        )

        if not pilihan.isdigit():
            console.print("[red]ID kelas harus berupa angka.[/red]")
            return

        kelas_id = int(pilihan)

        kelas_dipilih = next(
            (
                data for data in daftar_kelas
                if data["kelas_id"] == kelas_id
            ),
            None
        )

        if kelas_dipilih is None:
            console.print("[red]ID kelas tidak ditemukan.[/red]")
            return

        # Memeriksa kapasitas kelas.
        if kelas_dipilih["jumlah_peserta"] >= kelas_dipilih["kapasitas"]:
            console.print("[red]Kapasitas kelas sudah penuh.[/red]")
            return

        # Memeriksa apakah kelas pernah diambil sebelumnya.
        cursor.execute(
            """
            SELECT id, status
            FROM krs
            WHERE mahasiswa_id = %s AND kelas_id = %s
            """,
            (mahasiswa_id, kelas_id)
        )

        krs_lama = cursor.fetchone()

        if krs_lama and krs_lama["status"] == "diambil":
            console.print(
                "[yellow]Kelas tersebut sudah ada di KRS kamu.[/yellow]"
            )
            return

        if krs_lama:
            cursor.execute(
                """
                UPDATE krs
                SET status = 'diambil',
                    tanggal_pengambilan = CURDATE()
                WHERE id = %s
                """,
                (krs_lama["id"],)
            )
        else:
            cursor.execute(
                """
                INSERT INTO krs (
                    mahasiswa_id,
                    kelas_id,
                    tanggal_pengambilan,
                    status
                )
                VALUES (%s, %s, CURDATE(), 'diambil')
                """,
                (mahasiswa_id, kelas_id)
            )

        connection.commit()

        console.print(
            f"\n[green]Berhasil mengambil mata kuliah "
            f"{kelas_dipilih['nama_mk']}.[/green]"
        )

    except Exception as error:
        connection.rollback()
        console.print(
            f"[red]Terjadi kesalahan: {error}[/red]"
        )

    finally:
        connection.close()


def lihat_krs_saya():
    user = session.get_user()

    if user is None:
        return

    connection = get_connection()

    if connection is None:
        console.print("[red]Database tidak dapat dihubungkan.[/red]")
        return

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                kk.kode_kelas,
                kk.semester,
                kk.tahun_ajaran,
                k.tanggal_pengambilan
            FROM krs k
            JOIN mahasiswa m
                ON k.mahasiswa_id = m.id
            JOIN kelas_kuliah kk
                ON k.kelas_id = kk.id
            JOIN mata_kuliah mk
                ON kk.mata_kuliah_id = mk.id
            WHERE m.user_id = %s
                AND k.status = 'diambil'
            ORDER BY mk.nama_mk
        """

        cursor.execute(query, (user["id"],))
        daftar_krs = cursor.fetchall()

        if not daftar_krs:
            console.print(
                "[yellow]Kamu belum mengambil mata kuliah.[/yellow]"
            )
            return

        table = Table(
            title="KARTU RENCANA STUDI SAYA",
            border_style="cyan"
        )

        table.add_column("No", justify="center")
        table.add_column("Kode MK")
        table.add_column("Mata Kuliah")
        table.add_column("SKS", justify="center")
        table.add_column("Kelas", justify="center")
        table.add_column("Semester")
        table.add_column("Tahun Ajaran")

        total_sks = 0

        for nomor, data in enumerate(daftar_krs, start=1):
            total_sks += data["sks"]

            table.add_row(
                str(nomor),
                data["kode_mk"],
                data["nama_mk"],
                str(data["sks"]),
                data["kode_kelas"],
                data["semester"],
                str(data["tahun_ajaran"])
            )

        console.print(table)

        console.print(
            f"\n[bold cyan]Total mata kuliah: "
            f"{len(daftar_krs)}[/bold cyan]"
        )
        console.print(
            f"[bold green]Total SKS: {total_sks} SKS[/bold green]"
        )

    except Exception as error:
        console.print(
            f"[red]Terjadi kesalahan: {error}[/red]"
        )

    finally:
        connection.close()


def jadwal_perkuliahan():
    user = session.get_user()

    if user is None:
        return

    connection = get_connection()

    if connection is None:
        console.print("[red]Database tidak dapat dihubungkan.[/red]")
        return

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                mk.kode_mk,
                mk.nama_mk,
                mk.sks,
                kk.kode_kelas,
                j.hari,
                TIME_FORMAT(j.jam_mulai, '%H:%i') AS jam_mulai,
                TIME_FORMAT(j.jam_selesai, '%H:%i') AS jam_selesai,
                j.ruangan,
                d.nama AS nama_dosen
            FROM krs k
            JOIN mahasiswa m
                ON k.mahasiswa_id = m.id
            JOIN kelas_kuliah kk
                ON k.kelas_id = kk.id
            JOIN mata_kuliah mk
                ON kk.mata_kuliah_id = mk.id
            JOIN jadwal j
                ON kk.id = j.kelas_id
            JOIN dosen d
                ON kk.dosen_id = d.id
            WHERE m.user_id = %s
                AND k.status = 'diambil'
            ORDER BY
                FIELD(
                    j.hari,
                    'Senin',
                    'Selasa',
                    'Rabu',
                    'Kamis',
                    'Jumat',
                    'Sabtu',
                    'Minggu'
                ),
                j.jam_mulai
        """

        cursor.execute(query, (user["id"],))
        daftar_jadwal = cursor.fetchall()

        if not daftar_jadwal:
            console.print(
                "[yellow]Belum ada jadwal perkuliahan.[/yellow]"
            )
            return

        table = Table(
            title="JADWAL PERKULIAHAN",
            border_style="cyan"
        )

        table.add_column("Hari", style="cyan")
        table.add_column("Jam", justify="center")
        table.add_column("Kode MK")
        table.add_column("Mata Kuliah")
        table.add_column("SKS", justify="center")
        table.add_column("Kelas", justify="center")
        table.add_column("Dosen")
        table.add_column("Ruangan")

        for data in daftar_jadwal:
            jam = (
                f"{data['jam_mulai']} - "
                f"{data['jam_selesai']}"
            )

            table.add_row(
                data["hari"],
                jam,
                data["kode_mk"],
                data["nama_mk"],
                str(data["sks"]),
                data["kode_kelas"],
                data["nama_dosen"],
                data["ruangan"]
            )

        console.print(table)

    except Exception as error:
        console.print(
            f"[red]Terjadi kesalahan: {error}[/red]"
        )

    finally:
        connection.close()
