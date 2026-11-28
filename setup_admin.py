import secrets
from account_db import (
    init_admin_db, connect, create_user, promote_admin
)

init_admin_db()

with connect() as db:
    existing = db.execute(
        "SELECT user_id FROM admins LIMIT 1"
    ).fetchone()

if existing:
    print("ADMIN ALREADY EXISTS")
else:
    username = "darkadmin"

    with connect() as db:
        taken = db.execute(
            "SELECT id FROM users WHERE username = ?",
            (username,)
        ).fetchone()

    if taken:
        username = "darkadmin_" + secrets.token_hex(3)

    password = secrets.token_urlsafe(24)
    create_user(username, password)
    promote_admin(username)

    print("ADMIN CREATED")
    print("USERNAME:", username)
    print("Password generated. Store it securely.")
