import os
import re
import secrets
from pathlib import Path
from functools import wraps

from flask import (
    Blueprint, render_template, request, redirect,
    url_for, session, flash, jsonify
)

from account_db import init_db, create_user, authenticate_user, get_progress, init_admin_db, is_admin, get_all_users

auth_bp = Blueprint("auth", __name__)

def init_auth(app):
    secret_file = Path(__file__).with_name(".dark_hackers_secret")
    secret = os.environ.get("SECRET_KEY")

    if not secret:
        if os.environ.get("VERCEL"):
            raise RuntimeError("SECRET_KEY environment variable is required")

        if not secret_file.exists():
            fd = os.open(
                str(secret_file),
                os.O_WRONLY | os.O_CREAT | os.O_EXCL,
                0o600
            )
            with os.fdopen(fd, "w") as f:
                f.write(secrets.token_hex(32))

        secret = secret_file.read_text().strip()

    app.secret_key = secret
    init_db()
    init_admin_db()
    return app.secret_key

def csrf_token():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(24)
    return session["csrf_token"]

auth_bp.add_app_template_global(csrf_token, "csrf_token")

@auth_bp.before_app_request
def protect_academy():
    if request.path.startswith("/academy/") and not session.get("user_id"):
        return redirect(url_for("auth.login", next=request.path))

def valid_csrf():
    return secrets.compare_digest(
        session.get("csrf_token", ""),
        request.form.get("csrf_token", "")
    )

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        if not valid_csrf():
            flash("انتهت صلاحية الصفحة. حاول مرة أخرى.")
            return redirect(url_for("auth.register"))

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        if not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
            flash("اسم المستخدم: من 3 إلى 20 حرفًا أو رقمًا أو _")
        elif len(password) < 8:
            flash("كلمة المرور لازم تكون 8 أحرف على الأقل.")
        elif password != confirm:
            flash("كلمتا المرور غير متطابقتين.")
        else:
            try:
                user_id = create_user(username, password)
                session.clear()
                session["user_id"] = user_id
                session["username"] = username
                flash("تم إنشاء حسابك بنجاح.")
                return redirect(url_for("auth.dashboard"))
            except Exception:
                flash("اسم المستخدم مستخدم بالفعل، اختار اسمًا آخر.")

    return render_template("register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if not valid_csrf():
            flash("انتهت صلاحية الصفحة. حاول مرة أخرى.")
            return redirect(url_for("auth.login"))

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = authenticate_user(username, password)

        if user:
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            destination = request.form.get("next", "")
            if destination.startswith("/") and not destination.startswith("//"):
                return redirect(destination)
            return redirect(url_for("auth.dashboard"))

        flash("اسم المستخدم أو كلمة المرور غير صحيحة.")

    return render_template("login.html", next=request.args.get("next", ""))

@auth_bp.route("/logout", methods=["POST"])
def logout():
    if not valid_csrf():
        return "طلب غير صالح", 400
    session.clear()
    return redirect(url_for("auth.login"))

@auth_bp.route("/account")
def dashboard():
    if not session.get("user_id"):
        return redirect(url_for("auth.login"))

    from app import ACADEMY_SECTIONS
    from achievement_system import build_student_stats

    progress = get_progress(session["user_id"])

    valid_progress = [
        item for item in progress
        if item["section"] in ACADEMY_SECTIONS
        and isinstance(item["lesson_id"], int)
        and 0 <= item["lesson_id"] < len(
            ACADEMY_SECTIONS[item["section"]]["topics"]
        )
    ]

    completed_items = [
        item for item in valid_progress if item["completed"]
    ]

    total = sum(
        len(section["topics"])
        for section in ACADEMY_SECTIONS.values()
    )

    completed = len({
        (item["section"], item["lesson_id"])
        for item in completed_items
    })

    scores = [
        item["score"] for item in valid_progress
        if item["score"] is not None
    ]

    average = round(sum(scores) / len(scores)) if scores else 0
    percentage = round(completed * 100 / total) if total else 0

    stats = build_student_stats(completed)

    return render_template(
        "dashboard.html",
        progress=valid_progress,
        completed=completed,
        total=total,
        percentage=percentage,
        average=average,
        scores_count=len(scores),
        username=session.get("username"),
        stats=stats,
    )


@auth_bp.route("/account/progress/complete", methods=["POST"])
def complete_lesson():
    if not session.get("user_id"):
        return jsonify(ok=False, error="سجل الدخول أولاً"), 401

    if not secrets.compare_digest(
        session.get("csrf_token", ""),
        request.headers.get("X-CSRF-Token", "")
    ):
        return jsonify(ok=False, error="طلب غير صالح"), 400

    from account_db import save_progress
    from app import ACADEMY_SECTIONS

    data = request.get_json(silent=True) or {}
    section = str(data.get("section", ""))
    lesson_id = data.get("lesson_id")

    if (
        not re.fullmatch(r"[a-z_]{2,30}", section)
        or type(lesson_id) is not int
        or lesson_id < 0
    ):
        return jsonify(ok=False, error="بيانات غير صحيحة"), 400

    section_data = ACADEMY_SECTIONS.get(section)

    if not section_data:
        return jsonify(ok=False, error="القسم غير موجود"), 404

    if lesson_id >= len(section_data["topics"]):
        return jsonify(ok=False, error="الدرس غير موجود"), 404

    save_progress(
        session["user_id"],
        section,
        lesson_id,
        completed=True
    )

    return jsonify(ok=True, message="تم تسجيل إكمال الدرس")


@auth_bp.route("/account/progress/score", methods=["POST"])
def save_lesson_score():
    if not session.get("user_id"):
        return jsonify(ok=False, error="سجل الدخول أولاً"), 401

    if not secrets.compare_digest(
        session.get("csrf_token", ""),
        request.headers.get("X-CSRF-Token", "")
    ):
        return jsonify(ok=False, error="طلب غير صالح"), 400

    from academy_data import ACADEMY_LESSONS
    from account_db import save_progress

    data = request.get_json(silent=True) or {}
    section = str(data.get("section", ""))
    lesson_id = data.get("lesson_id")
    selected = data.get("selected")

    if (
        not re.fullmatch(r"[a-z_]{2,30}", section)
        or not isinstance(lesson_id, int) or lesson_id < 0
        or not isinstance(selected, int)
    ):
        return jsonify(ok=False, error="بيانات غير صحيحة"), 400

    lesson = ACADEMY_LESSONS.get((section, lesson_id))
    correct_answer = lesson["answer"] if lesson else 1
    correct = selected == correct_answer
    score = 100 if correct else 0

    save_progress(session["user_id"], section, lesson_id, score=score)

    return jsonify(ok=True, correct=correct, score=score)


@auth_bp.route("/admin")
def admin_dashboard():
    user_id = session.get("user_id")

    if not user_id:
        return redirect(url_for("auth.login", next="/admin"))

    if not is_admin(user_id):
        return "غير مصرح لك بدخول لوحة الإدارة", 403

    users = get_all_users()
    total_users = len(users)
    total_completed = sum(u["lessons_completed"] for u in users)

    return render_template(
        "admin.html",
        users=users,
        total_users=total_users,
        total_completed=total_completed
    )
