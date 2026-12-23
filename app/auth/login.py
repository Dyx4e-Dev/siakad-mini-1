
from app.core.database import get_connection
from app.core.security import verify_password
from app.auth.session import session


def login(username, password):
    connection = get_connection()

    if connection is None:
        return False, "Database tidak dapat dihubungkan."

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT id, username, password_hash, role, nama, is_active
            FROM users
            WHERE username = %s
            LIMIT 1
        """

        cursor.execute(query, (username,))
        user = cursor.fetchone()

        if not user:
            return False, "Username atau password salah."

        if not user["is_active"]:
            return False, "Akun sedang dinonaktifkan."

        if not verify_password(password, user["password_hash"]):
            return False, "Username atau password salah."

        session.start({
            "id": user["id"],
            "username": user["username"],
            "nama": user["nama"],
            "role": user["role"]
        })

        return True, "Login berhasil."

    except Exception as error:
        return False, f"Terjadi kesalahan: {error}"

    finally:
        connection.close()


def logout():
    session.clear()
