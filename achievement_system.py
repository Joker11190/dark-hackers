LEVELS = [
    {"name": "مبتدئ", "icon": "🌱", "min_xp": 0},
    {"name": "متعلم", "icon": "📘", "min_xp": 100},
    {"name": "متقدم", "icon": "⚡", "min_xp": 300},
    {"name": "محترف", "icon": "🔥", "min_xp": 700},
    {"name": "خبير", "icon": "💀", "min_xp": 1500},
]

ACHIEVEMENTS = [
    (1, "البداية", "🚀", "أكملت أول درس"),
    (5, "المثابر", "🏅", "أكملت خمسة دروس"),
    (10, "صائد المعرفة", "🎯", "أكملت عشرة دروس"),
    (20, "المحترف", "🔥", "أكملت عشرين درسًا"),
    (50, "أسطورة الأكاديمية", "👑", "أكملت خمسين درسًا"),
]

def build_student_stats(completed):
    completed = max(0, int(completed))
    xp = completed * 25

    current = LEVELS[0]
    following = None

    for i, level in enumerate(LEVELS):
        if xp >= level["min_xp"]:
            current = level
            following = LEVELS[i + 1] if i + 1 < len(LEVELS) else None

    if following:
        span = following["min_xp"] - current["min_xp"]
        progress = xp - current["min_xp"]
        percentage = min(100, int(progress * 100 / span))
    else:
        percentage = 100

    earned = [
        {
            "name": name,
            "icon": icon,
            "description": description,
        }
        for required, name, icon, description in ACHIEVEMENTS
        if completed >= required
    ]

    return {
        "xp": xp,
        "level": current,
        "next_level": following,
        "level_percentage": percentage,
        "achievements": earned,
        "achievement_count": len(earned),
    }
