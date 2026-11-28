from pathlib import Path

app_path = Path("app.py")
app = app_path.read_text(encoding="utf-8")

if 'from academy_data import ACADEMY_LESSONS' not in app:
    app = app.replace(
        'from flask import Flask, render_template',
        'from flask import Flask, render_template\nfrom academy_data import ACADEMY_LESSONS',
        1
    )

app = app.replace(
    'return render_template("academy.html", data=data)',
    'return render_template("academy.html", data=data, section_key=section)',
    1
)

route = '''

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
'''

if 'def academy_lesson(section, lesson_id):' not in app:
    marker = '\nif __name__ == "__main__":'
    if marker not in app:
        raise SystemExit("لم أجد موضع إضافة مسار الدرس في app.py")
    app = app.replace(marker, route + marker, 1)

app_path.write_text(app, encoding="utf-8")

data = r'''
ACADEMY_LESSONS = {
    ("web", 0): {
        "title": "HTML من الصفر حتى بناء أول صفحة",
        "intro": "في هذا الدرس ستتعلم كيف تبني هيكل صفحة ويب حقيقية، وتفهم وظيفة كل جزء من كود HTML، ثم تنفذ صفحة بنفسك.",
        "sections": [
            {
                "heading": "1. ما هي HTML؟",
                "body": """HTML اختصار HyperText Markup Language، ومعناها لغة ترميز النص التشعبي.

هي اللغة التي نستخدمها لتحديد هيكل صفحة الويب ومحتواها. عندما تفتح موقعاً، ستجد عناوين وفقرات وصوراً وروابط وأزراراً ونماذج. HTML هي التي تحدد هذه العناصر ومعناها داخل الصفحة.

من المهم أن تعرف أن HTML ليست لغة برمجة بالمعنى التقليدي؛ فهي لا تنفذ شروطاً وحلقات مثل Python أو JavaScript، لكنها تصف محتوى الصفحة وتنظمه.

تخيّل أنك تبني منزلاً: HTML تشبه الهيكل والغرف والأبواب، وCSS تشبه الدهانات والديكور، وJavaScript تضيف الحركة والتفاعل."""
            },
            {
                "heading": "2. كيف يعمل عنصر HTML؟",
                "body": """تُكتب العناصر غالباً باستخدام وسم بداية ووسم نهاية، وبينهما المحتوى.

مثال:
<h1>أهلاً بك</h1>

h1 هو اسم العنصر، والوسم الأول يحدد بداية العنوان، والوسم الثاني يبدأ بعلامة / ويحدد نهايته.

هناك عناصر لا تحتاج إلى وسم إغلاق منفصل، مثل img وbr.

يمكن أن تحتوي العناصر على خصائص تسمى Attributes، وهي معلومات إضافية توضع داخل وسم البداية. مثال:
<a href="https://example.com">افتح الرابط</a>

هنا href تحدد وجهة الرابط."""
            },
            {
                "heading": "3. الهيكل الأساسي لأي صفحة",
                "body": """كل صفحة HTML حديثة تبدأ عادةً بإعلان نوع المستند <!DOCTYPE html>.

بعد ذلك يأتي عنصر html الذي يحتوي الصفحة كلها. داخل head نضع معلومات الصفحة مثل الترميز والعنوان وإعدادات العرض، أما body فيحتوي على الأشياء التي تظهر للزائر.

meta charset="UTF-8" يساعد على عرض الحروف العربية بشكل صحيح.

وسم title يحدد اسم الصفحة الذي يظهر في تبويب المتصفح.

وسم viewport يجعل عرض الصفحة مناسباً لشاشات الهواتف والأجهزة المختلفة."""
            },
            {
                "heading": "4. أهم عناصر HTML",
                "body": """العناوين:
h1 عنوان رئيسي، ثم h2 وh3 للعناوين الفرعية حسب ترتيب المحتوى.

الفقرات:
p لكتابة النصوص والفقرات.

الروابط:
a مع الخاصية href للانتقال إلى صفحة أو موقع آخر.

الصور:
img مع الخاصية src لتحديد مكان الصورة، وalt لوصفها عند تعذر عرضها أو لقارئات الشاشة.

القوائم:
ul لقائمة غير مرتبة، وol لقائمة مرتبة، وli لكل عنصر داخل القائمة.

تقسيم الصفحة:
div حاوية عامة لتجميع العناصر، وsection لتجميع جزء له موضوع محدد، وheader وmain وfooter لتنظيم أجزاء الصفحة."""
            },
            {
                "heading": "5. فهم الخصائص Attributes",
                "body": """الخصائص تقدم معلومات إضافية عن العنصر.

أمثلة مهمة:
href تحدد عنوان الرابط.
src تحدد مصدر الصورة أو الملف.
alt تقدم وصفاً للصورة.
class تعطي العنصر اسماً يمكن استخدامه في CSS أو JavaScript.
id تعطي عنصراً معرفاً فريداً داخل الصفحة.
lang تحدد لغة المحتوى.

يمكن أن يحتوي العنصر على أكثر من خاصية، وتكتب كل خاصية داخل وسم البداية."""
            },
            {
                "heading": "6. تنظيم الكود وكتابة HTML سليمة",
                "body": """اكتب العناصر بترتيب واضح، واجعل العناصر الداخلية متداخلة داخل العنصر الأب بصورة صحيحة.

استخدم عنواناً رئيسياً واضحاً للصفحة، ولا تختَر العناوين لمجرد حجم الخط؛ اخترها حسب ترتيب المحتوى.

أضف وصف alt للصور، واستخدم نصاً واضحاً للروابط بدلاً من كتابة اضغط هنا في كل مكان.

تأكد من إغلاق العناصر التي تحتاج إلى إغلاق، ومن كتابة علامات الاقتباس حول قيم الخصائص."""
            },
            {
                "heading": "7. أخطاء شائعة عند المبتدئين",
                "body": """نسيان إغلاق وسم مثل p قد يجعل ترتيب الصفحة غير متوقع.

كتابة اسم خاصية بصورة خاطئة قد تمنع المتصفح من فهمها.

وضع محتوى الصفحة داخل head بدلاً من body خطأ شائع.

نسيان UTF-8 قد يؤدي إلى ظهور الحروف العربية بشكل غير صحيح.

كتابة مسار صورة غير صحيح يجعل الصورة لا تظهر.

عند حدوث مشكلة، افحص الكود بهدوء، وتأكد من أسماء الملفات والمسارات والوسوم."""
            },
            {
                "heading": "8. كيف تختبر صفحتك؟",
                "body": """احفظ الملف بامتداد html، مثلاً index.html.

افتح الملف باستخدام متصفح الهاتف أو الكمبيوتر. راقب العنوان والنصوص والروابط.

إذا عدّلت الكود، احفظ الملف ثم حدّث الصفحة في المتصفح حتى ترى التغيير.

في مشروع أكبر، افصل HTML عن CSS وJavaScript في ملفات مستقلة حتى يصبح العمل أسهل في التنظيم والصيانة."""
            }
        ],
        "examples": [
            {
                "title": "مثال كامل: صفحة تعريف بسيطة",
                "code": """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>صفحتي الأولى</title>
</head>
<body>
  <header>
    <h1>مرحباً بك في DARK HACKERS</h1>
  </header>

  <main>
    <section>
      <h2>من أنا؟</h2>
      <p>أنا أتعلم تطوير المواقع خطوة بخطوة.</p>
    </section>

    <section>
      <h2>أهدافي</h2>
      <ul>
        <li>تعلم HTML</li>
        <li>تعلم CSS</li>
        <li>تعلم JavaScript</li>
      </ul>
    </section>

    <a href="https://example.com">رابط تجريبي</a>
  </main>

  <footer>
    <p>جميع الحقوق محفوظة</p>
  </footer>
</body>
</html>"""
            },
            {
                "title": "مثال: إضافة صورة",
                "code": """<img
  src="images/logo.png"
  alt="شعار الأكاديمية"
  width="200"
>"""
            },
            {
                "title": "مثال: إنشاء قائمة",
                "code": """<ol>
  <li>تعلم الأساسيات</li>
  <li>نفذ أمثلة</li>
  <li>أنشئ مشروعاً</li>
</ol>"""
            }
        ],
        "task": "أنشئ ملفاً اسمه index.html. أضف عنواناً رئيسياً باسمك، وفقرة تعرف فيها بنفسك، وقائمة بثلاثة أهداف تعليمية، ورابطاً تجريبياً. افتح الملف في المتصفح وتأكد من ظهور كل العناصر.",
        "question": "ما الجزء الذي يحتوي عادةً على المحتوى الظاهر للزائر؟",
        "options": ["head", "body", "title"],
        "answer": 1,
        "why": "عنصر body يحتوي على المحتوى الذي يظهر داخل صفحة الويب."
    }
}
'''
Path("academy_data.py").write_text(data, encoding="utf-8")

academy_template = r'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#080b0a">
<title>{{ data.title }} | DARK HACKERS</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#080b0a;color:#eee;font-family:Arial}
header{padding:20px;background:#101512;border-bottom:1px solid #29352f}
header a{color:#ff4654;text-decoration:none;font-weight:bold}
main{max-width:900px;margin:25px auto;padding:16px}
.hero,.lesson{background:#111715;border:1px solid #29352f;border-radius:14px;padding:20px;margin-bottom:16px}
h1,h2{color:#ff4654}
p{color:#bbb;line-height:2}
.item{display:block;padding:16px;margin:10px 0;background:#080d0a;border:1px solid #26372d;border-radius:9px;color:#eee;text-decoration:none}
.item:hover{border-color:#ff303b}
footer{text-align:center;color:#777;padding:25px}
</style>
</head>
<body>
<header><a href="/">💀 DARK HACKERS</a> | ACADEMY</header>
<main>
<section class="hero">
<h1>{{ data.icon }} {{ data.title }}</h1>
<p>{{ data.description }}</p>
<p>اختر موضوعاً لفتح الدرس والشرح والتطبيق والاختبار.</p>
</section>
<section class="lesson">
<h2>📚 محتويات القسم</h2>
{% for topic in data.topics %}
<a class="item" href="/academy/{{ section_key }}/{{ loop.index0 }}">
◈ {{ loop.index }}. {{ topic }} — افتح الدرس ←
</a>
{% endfor %}
</section>
<a href="/" style="color:#ff5964">← العودة للرئيسية</a>
</main>
<footer>💀 DARK HACKERS © 2026</footer>
</body>
</html>'''
Path("templates/academy.html").write_text(academy_template, encoding="utf-8")

lesson_template = r'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#080b0a">
<title>{{ lesson.title }} | DARK HACKERS</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#080b0a;color:#eee;font-family:Arial}
header{padding:18px;background:#101512;border-bottom:1px solid #29352f}
header a{color:#ff5964;text-decoration:none}
main{max-width:900px;margin:25px auto;padding:15px}
section{background:#111715;border:1px solid #29352f;border-radius:13px;padding:20px;margin-bottom:16px}
h1,h2,h3{color:#ff4654}
p,li{color:#ccc;line-height:2;font-size:16px}
pre{direction:ltr;text-align:left;white-space:pre-wrap;overflow-wrap:anywhere;background:#050706;color:#7dffad;padding:16px;border-radius:9px;border:1px solid #26372d}
button,.nav a{background:#8d1727;color:white;border:0;padding:12px 17px;border-radius:8px;cursor:pointer;text-decoration:none;display:inline-block;margin:5px}
button:hover,.nav a:hover{background:#bd2638}
.nav{display:flex;justify-content:space-between;flex-wrap:wrap}
#result{font-weight:bold;line-height:1.8}
</style>
</head>
<body>
<header><a href="/">💀 DARK HACKERS</a> / <a href="/academy/{{ section }}">{{ data.title }}</a></header>
<main>
<section>
<h1>{{ lesson.title }}</h1>
<p>{{ lesson.intro }}</p>
</section>

{% for part in lesson.sections %}
<section>
<h2>{{ part.heading }}</h2>
<p style="white-space:pre-line">{{ part.body }}</p>
</section>
{% endfor %}

{% for example in lesson.examples %}
<section>
<h2>💻 {{ example.title }}</h2>
<pre class="code">{{ example.code }}</pre>
<button onclick="copyCode(this)">نسخ المثال</button>
</section>
{% endfor %}

<section>
<h2>🎯 التطبيق العملي</h2>
<p>{{ lesson.task }}</p>
</section>

<section>
<h2>🧠 اختبر فهمك</h2>
<p>{{ lesson.question }}</p>
{% for option in lesson.options %}
<label style="display:block;padding:10px;color:#ddd">
<input type="radio" name="answer" value="{{ loop.index0 }}"> {{ option }}
</label>
{% endfor %}
<button onclick="checkAnswer()">تحقق من الإجابة</button>
<p id="result"></p>
</section>

<div class="nav">
{% if lesson_id > 0 %}
<a href="/academy/{{ section }}/{{ lesson_id - 1 }}">← الدرس السابق</a>
{% endif %}
{% if lesson_id + 1 < total %}
<a href="/academy/{{ section }}/{{ lesson_id + 1 }}">الدرس التالي →</a>
{% else %}
<a href="/academy/{{ section }}">العودة للقسم</a>
{% endif %}
</div>
</main>
<script>
const correctAnswer = {{ lesson.answer }};
const explanation = {{ lesson.why|tojson }};
function checkAnswer(){
 const selected=document.querySelector('input[name="answer"]:checked');
 const result=document.getElementById("result");
 if(!selected){result.textContent="اختر إجابة أولاً.";return;}
 if(Number(selected.value)===correctAnswer){
  result.textContent="✅ إجابة صحيحة! "+explanation;
  result.style.color="#35ff91";
 }else{
  result.textContent="❌ إجابة غير صحيحة. راجع الشرح وحاول مرة أخرى.";
  result.style.color="#ff5964";
 }
}
function copyCode(button){
 const code=button.previousElementSibling.innerText;
 if(navigator.clipboard){
  navigator.clipboard.writeText(code).then(()=>{
   button.textContent="تم النسخ ✓";
  }).catch(()=>{button.textContent="انسخ الكود يدوياً";});
 }else{
  button.textContent="انسخ الكود يدوياً";
 }
}
</script>
</body>
</html>'''
Path("templates/lesson.html").write_text(lesson_template, encoding="utf-8")

print("تم إنشاء ملفات الأكاديمية والدرس الموسع.")
