def build_lesson(section, section_data, lesson_id, topic):
    title = section_data.get("title", section)
    icon = section_data.get("icon", "📘")

    intro = (
        f"أهلاً بك في درس {topic} من {title}. "
        f"في الدرس ده هنتعلم المفهوم الأساسي، وهنفهم "
        "استخداماته، ونتدرب عليه خطوة بخطوة."
    )

    sections = [
        {
            "heading": f"1. ما هو {topic}؟",
            "body": (
                f"{topic} من الموضوعات المهمة داخل مسار {title}. "
                "ابدأ بفهم معناه، والهدف من استخدامه، والمشكلة "
                "التي يساعدك على حلها. لا تحفظ المصطلحات فقط؛ "
                "حاول تفهم العلاقة بينها وبين باقي أجزاء المسار."
            )
        },
        {
            "heading": "2. المفاهيم الأساسية",
            "body": (
                f"قبل التطبيق على {topic}، تعرّف على المصطلحات "
                "الرئيسية، وافهم وظيفة كل جزء. قسّم الموضوع إلى "
                "خطوات صغيرة، واكتب ملاحظاتك، ثم اربط كل مفهوم "
                "بمثال عملي واضح."
            )
        },
        {
            "heading": "3. التطبيق العملي",
            "body": (
                f"افتح بيئة تدريب مناسبة وابدأ تجربة {topic}. "
                "نفّذ تجربة صغيرة، وسجّل النتيجة، وغيّر عنصرًا "
                "واحدًا في كل مرة حتى تفهم تأثيره. استخدم فقط "
                "مشروعاتك وحساباتك وبيئات التدريب المصرح بها."
            )
        },
        {
            "heading": "4. الأخطاء الشائعة",
            "body": (
                "من الأخطاء الشائعة التسرع في التطبيق قبل فهم "
                "الأساسيات، ونسخ الأوامر دون معرفة وظيفتها، "
                "وتجاهل رسائل الخطأ. اقرأ النتيجة، وحدد سبب "
                "المشكلة، ثم جرّب حلًا واحدًا في كل مرة."
            )
        },
        {
            "heading": "5. ملخص الدرس",
            "body": (
                f"أصبحت لديك بداية عملية لفهم {topic}. "
                "راجع المفاهيم، وأعد تنفيذ التجربة بنفسك، "
                "واكتب ملخصًا قصيرًا لما تعلمته قبل الانتقال "
                "إلى الدرس التالي."
            )
        }
    ]

    examples = [
        {
            "title": "مثال تطبيقي آمن",
            "code": (
                f"# DARK HACKERS\n"
                f"# Lesson: {topic}\n"
                f"print('Learning {topic}')\n"
                f"print('Practice safely')"
            )
        }
    ]

    return {
        "title": topic,
        "intro": intro,
        "sections": sections,
        "examples": examples,
        "task": (
            f"أنشئ ملخصًا من خمس نقاط عن {topic}، "
            "ثم نفّذ تجربة بسيطة داخل بيئة تدريب آمنة، "
            "واكتب النتيجة والأخطاء التي واجهتك."
        ),
        "question": f"ما أفضل طريقة لتعلم {topic}؟",
        "options": [
            "حفظ المصطلحات دون تطبيق",
            "فهم الأساسيات ثم التطبيق العملي الآمن",
            "نسخ أوامر مجهولة وتشغيلها مباشرة"
        ],
        "answer": 1,
        "why": (
            "الفهم والتطبيق التدريجي داخل بيئة آمنة "
            "يساعدان على التعلم الصحيح."
        )
    }


def fill_missing_lessons(lessons, sections):
    added = []

    for section, data in sections.items():
        for lesson_id, topic in enumerate(data.get("topics", [])):
            key = (section, lesson_id)

            if key not in lessons:
                lessons[key] = build_lesson(
                    section, data, lesson_id, topic
                )
                added.append(key)

    return added
