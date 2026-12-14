import hashlib
import hmac
import re
import secrets
import sqlite3
from pathlib import Path


# Store account records beside the app, never in the browser or source code.
DATABASE_PATH = Path(__file__).with_name("ai_interviewer.db")
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# Create the account table once before a login or signup request.
def initialize_auth_database():
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()
    finally:
        connection.close()


# Normalize email addresses so login and signup use the same spelling.
def normalize_email(email):
    return email.strip().lower()


# Validate the basic account fields before touching the database.
def validate_account(name, email, password, confirm_password=None):
    if len(name.strip()) < 2:
        return "Please enter your name."
    if not EMAIL_PATTERN.fullmatch(normalize_email(email)):
        return "Please enter a valid email address."
    if len(password) < 8:
        return "Your password must be at least 8 characters."
    if confirm_password is not None and password != confirm_password:
        return "Your passwords do not match."
    return None


# Hash passwords with a unique salt using the standard library.
def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(32)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200_000
    ).hex()
    return salt, password_hash


# Add a new account and return a safe public account dictionary.
def create_account(name, email, password):
    initialize_auth_database()
    normalized_email = normalize_email(email)
    salt, password_hash = hash_password(password)
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        cursor = connection.execute(
            """
            INSERT INTO users (name, email, password_salt, password_hash)
            VALUES (?, ?, ?, ?)
            """,
            (name.strip(), normalized_email, salt, password_hash)
        )
        connection.commit()
        return {
            "id": cursor.lastrowid,
            "name": name.strip(),
            "email": normalized_email
        }
    except sqlite3.IntegrityError:
        raise ValueError("An account with this email already exists.")
    finally:
        connection.close()


# Authenticate only when the normalized email and password both match.
def authenticate_account(email, password):
    initialize_auth_database()
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        row = connection.execute(
            """
            SELECT id, name, email, password_salt, password_hash
            FROM users
            WHERE email = ?
            """,
            (normalize_email(email),)
        ).fetchone()
    finally:
        connection.close()

    if row is None:
        return None

    _, password_hash = hash_password(password, row[3])
    if not hmac.compare_digest(password_hash, row[4]):
        return None

    return {
        "id": row[0],
        "name": row[1],
        "email": row[2]
    }
