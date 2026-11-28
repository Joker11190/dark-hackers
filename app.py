from flask import Flask, render_template
from academy_data import ACADEMY_LESSONS
from auth_system import auth_bp, init_auth

app = Flask(__name__)
init_auth(app)
app.register_blueprint(auth_bp)

app.config.update(
    DEBUG=False,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/tools")
def tools():
    return render_template("tools.html")

@app.route("/termux")
def termux():
    return render_template("termux.html")

@app.route("/cyber")
def cyber():
    return render_template("cyber.html")

@app.route("/lessons")
def lessons():
    return render_template("lessons.html")


ACADEMY_SECTIONS = {
    "web": {
        "title": "تطوير المواقع",
        "icon": "🌐",
        "description": "تعلم تصميم وبرمجة ونشر المواقع.",
        "topics": ["HTML", "CSS", "JavaScript", "Python Flask",
                   "Git و GitHub", "Vercel و Render", "الدومينات و HTTPS"]
    },
    "python": {
        "title": "Python Academy",
        "icon": "🐍",
        "description": "تعلم Python من البداية حتى بناء المشاريع.",
        "topics": ["المتغيرات", "الشروط", "الحلقات", "الدوال",
                   "القوائم", "الملفات", "قواعد البيانات", "المشاريع"]
    },
    "programming": {
        "title": "أكاديمية البرمجة",
        "icon": "💻",
        "description": "تعرف على لغات البرمجة ومجالات استخدامها.",
        "topics": ["Python", "JavaScript", "C", "C++",
                   "Java", "PHP", "SQL", "APIs"]
    },
    "hacking": {
        "title": "الاختراق الأخلاقي",
        "icon": "🕵️",
        "description": "تعلم اختبار الأمان في بيئات تملك تصريحاً لاختبارها.",
        "topics": ["مبادئ الاختبار الأخلاقي", "Kali Linux",
                   "Nmap", "Burp Suite", "Wireshark",
                   "تحليل النتائج", "إصلاح الثغرات"]
    },
    "vulnerabilities": {
        "title": "مختبر الثغرات",
        "icon": "🔍",
        "description": "اكتشاف الثغرات وفهم أسبابها وطرق إصلاحها.",
        "topics": ["OWASP Top 10", "SQL Injection",
                   "XSS", "CSRF", "فحص الكود",
                   "تأمين التطبيقات"]
    },
    "network": {
        "title": "أمن الشبكات",
        "icon": "📡",
        "description": "تعلم الشبكات وتحليل الاتصالات وحمايتها.",
        "topics": ["IP", "DNS", "TCP/IP", "Ports",
                   "Firewall", "Wireshark", "Network Security"]
    },
    "linux": {
        "title": "Linux و Kali Linux",
        "icon": "🐧",
        "description": "تعلم أنظمة لينكس وإدارة النظام والطرفية.",
        "topics": ["Linux Commands", "إدارة الملفات",
                   "الصلاحيات", "المستخدمون", "الحزم",
                   "Bash Scripting"]
    },
    "android": {
        "title": "تطوير تطبيقات Android",
        "icon": "📱",
        "description": "تعلم بناء تطبيقات أندرويد.",
        "topics": ["أساسيات Android", "Java و Kotlin",
                   "واجهات التطبيقات", "APIs",
                   "التخزين", "إنشاء APK"]
    },
    "deployment": {
        "title": "مركز نشر المواقع",
        "icon": "🚀",
        "description": "انشر مشروعك واجعله متاحاً على الإنترنت.",
        "topics": ["GitHub", "رفع المشروع",
                   "Vercel", "Render", "إعداد الاستضافة",
                   "متغيرات البيئة", "HTTPS", "حل أخطاء النشر"]
    },
    "labs": {
        "title": "المعامل العملية",
        "icon": "🧪",
        "description": "تدريبات عملية واختبارات في بيئة تعليمية آمنة.",
        "topics": ["تدريب Linux", "مشاريع Python",
                   "تطوير المواقع", "تحليل الشبكات",
                   "اختبار أمان محلي", "تحديات تعليمية"]
    },

    "tiktok": {
        "title": "TikTok Academy",
        "icon": "🎵",
        "description": "تعلم إدارة وحماية حساب تيك توك وحل مشكلات الحظر والاسترجاع.",
        "topics": ["إنشاء وتأمين الحساب", "أسباب الحظر والتقييد", "استئناف قرارات الحظر", "استرجاع الحساب المسروق", "الخصوصية والإعدادات", "كشف الروابط الاحتيالية"]
    },
    "instagram": {
        "title": "Instagram Academy",
        "icon": "📸",
        "description": "تعلم حماية إنستجرام واستعادة الحسابات وإدارة الخصوصية.",
        "topics": ["إعداد الحساب وتأمينه", "استرجاع الحساب المسروق", "حل التعطيل والتقييد", "تأمين البريد الإلكتروني", "التحقق بخطوتين", "كشف التصيد والاحتيال"]
    },
    "whatsapp": {
        "title": "WhatsApp Academy",
        "icon": "💬",
        "description": "تعلم حماية واتساب واستعادة الحساب وحل مشكلاته.",
        "topics": ["إعداد الحساب بأمان", "التحقق بخطوتين", "استعادة الحساب", "حل مشكلات الحظر", "حماية المحادثات والنسخ الاحتياطية", "كشف الرسائل والروابط المزيفة"]
    },
    "facebook": {
        "title": "Facebook Academy",
        "icon": "📘",
        "description": "تعلم حماية حساب فيسبوك والصفحات واستعادة الوصول.",
        "topics": ["تأمين الحساب", "استرجاع الحساب المسروق", "حل القفل والتعطيل", "حماية الصفحات", "إعدادات الخصوصية", "كشف محاولات التصيد"]
    },
    "telegram": {
        "title": "Telegram Academy",
        "icon": "✈️",
        "description": "تعلم القنوات والجروبات والبوتات وحماية حساب تليجرام.",
        "topics": ["إعداد الحساب والخصوصية", "القنوات والجروبات", "إنشاء بوت تعليمي", "استرجاع الحساب", "الجلسات والأجهزة المتصلة", "الحماية من الاحتيال"]
    },
    "ai_voice": {
        "title": "AI Voice Assistant",
        "icon": "🤖",
        "description": "تعلم بناء مساعد صوتي يتفاعل مع المستخدم باستخدام الذكاء الاصطناعي.",
        "topics": ["مقدمة في المساعدات الصوتية", "تحويل الكلام إلى نص", "تحويل النص إلى كلام", "تصميم واجهة المحادثة", "ربط خدمات الذكاء الاصطناعي", "بناء نموذج مساعد صوتي"]
    },
    "virus_lab": {
        "title": "DARK VIRUS LAB",
        "icon": "☠️",
        "description": "موسوعة البرمجيات الخبيثة وتحليلها ومحاكاة سلوكها بأمان.",
        "topics": ["أنواع البرمجيات الخبيثة", "كيف تعمل الفيروسات", "Trojan وWorm وRansomware", "محاكاة فيروس تعليمي غير ضار", "تحليل السلوك المشبوه", "اكتشاف البرمجيات الخبيثة وإزالتها"]
    },
    "dark_labs": {
        "title": "DARK LABS",
        "icon": "🕷️",
        "description": "مختبر تجارب الأمن السيبراني والسكربتات التعليمية الآمنة.",
        "topics": ["قواعد المختبر الآمن", "سكربتات Python تعليمية", "تحليل الملفات المشبوهة", "أساسيات أمن أرقام الهواتف", "تدريب الشبكات محلياً", "تحديات الأمن السيبراني"]
    },

}


# DARK HACKERS - Automatic missing lesson builder
from curriculum_builder import fill_missing_lessons

GENERATED_LESSONS = fill_missing_lessons(
    ACADEMY_LESSONS,
    ACADEMY_SECTIONS
)

@app.route("/academy/<section>")
def academy_section(section):
    data = ACADEMY_SECTIONS.get(section)
    if data is None:
        return "القسم غير موجود", 404
    return render_template("academy.html", data=data, section_key=section)

@app.route("/academy/<section>/<int:lesson_id>")
def academy_lesson(section, lesson_id):
    data = ACADEMY_SECTIONS.get(section)
    if data is None or lesson_id < 0 or lesson_id >= len(data["topics"]):
        return "الدرس غير موجود", 404

    lesson = ACADEMY_LESSONS.get((section, lesson_id))
    if lesson is None:
        topic = data["topics"][lesson_id]
        lesson = {
            "title": topic,
            "intro": "هذا الموضوع جزء من مسار " + data["title"],
            "sections": [
                {"heading": "مقدمة", "body": "ابدأ بفهم المصطلحات الأساسية، ثم تعرّف على وظيفة هذا الموضوع واستخداماته."},
                {"heading": "طريقة التعلم", "body": "اقرأ المفاهيم، وجرّب الأمثلة داخل بيئة تدريب آمنة، ثم دوّن ما تعلمته."},
                {"heading": "التطبيق", "body": "نفّذ مشروعاً صغيراً مرتبطاً بالموضوع، وراجع النتائج والأخطاء."}
            ],
            "examples": [],
            "task": "اكتب ملخصاً لما تعلمته، ونفّذ مثالاً عملياً بسيطاً.",
            "question": "ما أفضل أسلوب لتعلم هذا الموضوع؟",
            "options": ["الحفظ فقط", "الفهم والتطبيق", "تجربة أوامر مجهولة على أجهزة الآخرين"],
            "answer": 1,
            "why": "الفهم والتطبيق في بيئة آمنة هما أساس التعلم."
        }

    return render_template(
        "lesson.html",
        data=data,
        lesson=lesson,
        section=section,
        lesson_id=lesson_id,
        total=len(data["topics"])
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
