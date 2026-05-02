import streamlit as st
import random
import requests

# ---------------- TRANSLATIONS & DICTIONARIES ---------------- #

ui_text = {
    "en": {
        "title": "🇲🇦🌍 Global & Moroccan Low-Salt Planner",
        "subtitle": "Designed for hypertensive patients (≤ 2 g salt/day)",
        "sidebar_title": "⚙️ Settings",
        "lang_select": "Select Language / اختر اللغة / Choisissez la langue",
        "btn_generate": "🔄 Generate New Meal Plan",
        "meal_plan": "🥗 Your Meal Plan",
        "total_sodium": "Total Sodium",
        "total_salt": "Total Salt",
        "within_limit": "✅ Within recommended limit",
        "exceeds_limit": "❌ Exceeds limit",
        "tips_title": "💡 Tips for Hypertensive Patients",
        "tips": """
* **Moroccan Classics:** Reduce bread (khobz), avoid preserved lemons/olives, and lean heavily on cumin, paprika, and herbs instead of salt.
* **Taco Night:** Use soft corn tortillas instead of flour tortillas. Avoid pre-packaged taco seasoning and skip the cheese.
* **Pizza Night:** Opt for a cauliflower or whole-wheat thin crust. Use fresh mozzarella sparingly and load up on fresh veggies.
        """,
        "no_image": "No Image",
        "meals": {"Breakfast": "Breakfast", "Snack 1": "Morning Snack", "Lunch": "Lunch", "Snack 2": "Afternoon Snack", "Dinner": "Dinner"}
    },
    "fr": {
        "title": "🇲🇦🌍 Planificateur de Repas Faible en Sel",
        "subtitle": "Conçu pour les patients hypertendus (≤ 2 g de sel/jour)",
        "sidebar_title": "⚙️ Paramètres",
        "lang_select": "Sélectionnez la langue",
        "btn_generate": "🔄 Générer un nouveau plan",
        "meal_plan": "🥗 Votre Plan de Repas",
        "total_sodium": "Sodium Total",
        "total_salt": "Sel Total",
        "within_limit": "✅ Dans la limite recommandée",
        "exceeds_limit": "❌ Dépasse la limite",
        "tips_title": "💡 Conseils pour les patients hypertendus",
        "tips": """
* **Classiques Marocains :** Réduisez le pain, évitez les citrons confits/olives, et utilisez du cumin, du paprika et des herbes au lieu du sel.
* **Soirée Tacos :** Utilisez des tortillas de maïs souples. Évitez les assaisonnements préemballés et ignorez le fromage.
* **Soirée Pizza :** Optez pour une croûte de chou-fleur ou de blé entier. Utilisez de la mozzarella fraîche avec parcimonie et ajoutez beaucoup de légumes.
        """,
        "no_image": "Pas d'image",
        "meals": {"Breakfast": "Petit-déjeuner", "Snack 1": "Collation du matin", "Lunch": "Déjeuner", "Snack 2": "Collation de l'après-midi", "Dinner": "Dîner"}
    },
    "ar": {
        "title": "🇲🇦🌍 مخطط الوجبات قليلة الملح",
        "subtitle": "مصمم لمرضى ارتفاع ضغط الدم (≤ 2 جم ملح / يوم)",
        "sidebar_title": "⚙️ الإعدادات",
        "lang_select": "اختر اللغة",
        "btn_generate": "🔄 إنشاء خطة وجبات جديدة",
        "meal_plan": "🥗 خطة الوجبات الخاصة بك",
        "total_sodium": "إجمالي الصوديوم",
        "total_salt": "إجمالي الملح",
        "within_limit": "✅ ضمن الحد الموصى به",
        "exceeds_limit": "❌ يتجاوز الحد",
        "tips_title": "💡 نصائح لمرضى ارتفاع ضغط الدم",
        "tips": """
* **الأطباق المغربية:** قلل من الخبز، تجنب الليمون المخلل والزيتون، واعتمد على الكمون والبابريكا والأعشاب بدلاً من الملح.
* **التاكو:** استخدم تورتيلا الذرة بدلاً من الدقيق. تجنب التوابل الجاهزة وتخطى الجبن.
* **البيتزا:** اختر عجينة القرنبيط أو القمح الكامل. استخدم الموزاريلا الطازجة باعتدال وأكثر من الخضار.
        """,
        "no_image": "لا توجد صورة",
        "meals": {"Breakfast": "فطور", "Snack 1": "وجبة خفيفة صباحية", "Lunch": "غداء", "Snack 2": "وجبة خفيفة مسائية", "Dinner": "عشاء"}
    },
    "tz": {
        "title": "🇲🇦🌍 Asɣiwes n Wučči War Tisnt",
        "subtitle": "I wid yuḍn s ssekkwa n idammn (≤ 2 g tisnt/ass)",
        "sidebar_title": "⚙️ Iɣewwaren",
        "lang_select": "Fren Tutlayt",
        "btn_generate": "🔄 Snulfu asɣiwes amaynu",
        "meal_plan": "🥗 Asɣiwes n wučči nnk",
        "total_sodium": "Aɣrud n Sodyum",
        "total_salt": "Aɣrud n Tisnt",
        "within_limit": "✅ Illa g waddag imṣaḍn",
        "exceeds_limit": "❌ Izzri addag",
        "tips_title": "💡 Imesliyen i yimuḍan",
        "tips": """
* **Tiramt n Lmeɣrib:** Qqes aɣrum, tḥader iskkiln d zzitun, sqdcm lkammun d tḥmira g wemkan n tisnt.
* **Tacos:** Sqdcm aɣrum n usngar. Tḥader tisnt n tsila.
* **Pizza:** Fren aɣrum n yirdn. Sqdcm ɣir imik n frumaj, terna xef lxoḍra.
        """,
        "no_image": "Ur tlli tewlaft",
        "meals": {"Breakfast": "Lafḍur", "Snack 1": "Tirmt 1", "Lunch": "Imkli", "Snack 2": "Tirmt 2", "Dinner": "Imnsi"}
    }
}

# Default menu now includes translations for each food item's name
default_menu = {
    "breakfast": [
        {"name": {"en": "Khobz + olive oil + yogurt", "fr": "Pain + huile d'olive + yaourt", "ar": "خبز + زيت زيتون + زبادي", "tz": "Aɣrum + zzit + danun"}, "sodium": 180, "image_url": "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=200"},
        {"name": {"en": "Oatmeal + banana + yogurt", "fr": "Flocons d'avoine + banane + yaourt", "ar": "شوفان + موز + زبادي", "tz": "Oatmeal + banan + danun"}, "sodium": 120, "image_url": "https://images.unsplash.com/photo-1517673132405-a56a62b18caf?w=200"},
        {"name": {"en": "Avocado Toast (No Salt)", "fr": "Toast à l'avocat (Sans sel)", "ar": "توست الأفوكادو (بدون ملح)", "tz": "Aɣrum s l'avocat (War tisnt)"}, "sodium": 140, "image_url": "https://images.unsplash.com/photo-1603048297172-c92544798d5e?w=200"}
    ],
    "lunch": [
        {"name": {"en": "Vegetable tagine + small bread", "fr": "Tajine de légumes + petit pain", "ar": "طاجين خضار + خبز صغير", "tz": "Tajin n lxoḍra + aɣrum amẓyan"}, "sodium": 250, "image_url": "https://images.unsplash.com/photo-1541518763669-27fef04b14ea?w=200"},
        {"name": {"en": "Low-Sodium Chicken Tacos", "fr": "Tacos au poulet (Faible en sel)", "ar": "تاكو الدجاج (قليل الصوديوم)", "tz": "Tacos n wayaḍiḍ (War tisnt)"}, "sodium": 220, "image_url": "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=200"},
        {"name": {"en": "Couscous with vegetables", "fr": "Couscous aux légumes", "ar": "كسكس بالخضار", "tz": "Sksu s lxoḍra"}, "sodium": 300, "image_url": "https://images.unsplash.com/photo-1582576163090-09d3b6982c5e?w=200"}
    ],
    "dinner": [
        {"name": {"en": "Harira (no salt) + fruit", "fr": "Harira (sans sel) + fruit", "ar": "حريرة (بدون ملح) + فاكهة", "tz": "Lḥrira (War tisnt) + lfakya"}, "sodium": 220, "image_url": "https://images.unsplash.com/photo-1547592180-85f173990554?w=200"},
        {"name": {"en": "Veggie Pizza (Low-sodium)", "fr": "Pizza végétarienne (Faible en sel)", "ar": "بيتزا نباتية (قليلة الصوديوم)", "tz": "Pizza n lxoḍra (War tisnt)"}, "sodium": 260, "image_url": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=200"},
        {"name": {"en": "Grilled sardines + zaalouk", "fr": "Sardines grillées + zaalouk", "ar": "سردين مشوي + زعلوك", "tz": "Sardin n takat + zaalouk"}, "sodium": 280, "image_url": "https://images.unsplash.com/photo-1615141982883-c7ad0e69fd62?w=200"}
    ],
    "snacks": [
        {"name": {"en": "Apple + unsalted almonds", "fr": "Pomme + amandes (sans sel)", "ar": "تفاح + لوز (بدون ملح)", "tz": "Tteffaḥ + lluz (War tisnt)"}, "sodium": 10, "image_url": "https://images.unsplash.com/photo-1568702846914-96b305d2aaeb?w=200"},
        {"name": {"en": "Orange", "fr": "Orange", "ar": "برتقال", "tz": "Limun"}, "sodium": 5, "image_url": "https://images.unsplash.com/photo-1582979512210-99b6a53386f9?w=200"},
        {"name": {"en": "Plain yogurt", "fr": "Yaourt nature", "ar": "زبادي سادة", "tz": "Danun"}, "sodium": 50, "image_url": "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=200"}
    ]
}

# ---------------- FUNCTIONS ---------------- #

@st.cache_data(ttl=3600)
def fetch_menu_from_website(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return default_menu

def generate_random_meal_plan(menu):
    return {
        "Breakfast": random.choice(menu["breakfast"]),
        "Snack 1": random.choice(menu["snacks"]),
        "Lunch": random.choice(menu["lunch"]),
        "Snack 2": random.choice(menu["snacks"]),
        "Dinner": random.choice(menu["dinner"]),
    }

def calculate_total_sodium(plan):
    return sum(meal["sodium"] for meal in plan.values())

def adjust_meal_if_needed(plan, menu, max_sodium=800):
    total = calculate_total_sodium(plan)
    while total > max_sodium:
        highest_meal = max(plan, key=lambda x: plan[x]["sodium"])
        if highest_meal == "Lunch": plan["Lunch"] = min(menu["lunch"], key=lambda x: x["sodium"])
        elif highest_meal == "Dinner": plan["Dinner"] = min(menu["dinner"], key=lambda x: x["sodium"])
        elif highest_meal == "Breakfast": plan["Breakfast"] = min(menu["breakfast"], key=lambda x: x["sodium"])
        total = calculate_total_sodium(plan)
    return plan, total

# ---------------- UI ---------------- #

st.set_page_config(page_title="Global & Moroccan Low-Salt Planner", layout="centered")

# Sidebar Configuration
st.sidebar.header("⚙️ Settings")
language_options = {"English": "en", "Français": "fr", "العربية": "ar", "Tamazight": "tz"}
selected_lang_name = st.sidebar.selectbox("Language / اللغة / Langue / Tutlayt", list(language_options.keys()))
lang = language_options[selected_lang_name]
t = ui_text[lang] # Get translations for the selected language

st.sidebar.write("---")
st.sidebar.header("🌐 Web Integration")
data_url = st.sidebar.text_input("Menu JSON URL (Optional):", "")

# Load Data
current_menu = fetch_menu_from_website(data_url) if data_url else default_menu

# Direction handling for Arabic (Right-to-Left)
if lang == "ar":
    st.markdown("""<style>body, .stApp {text-align: right; direction: rtl;}</style>""", unsafe_allow_html=True)

# Main UI
st.title(t["title"])
st.write(t["subtitle"])

if st.button(t["btn_generate"], type="primary"):
    plan = generate_random_meal_plan(current_menu)
    plan, total_sodium = adjust_meal_if_needed(plan, current_menu)

    st.subheader(t["meal_plan"])

    for meal_key, details in plan.items():
        col1, col2 = st.columns([1, 4])
        with col1:
            if "image_url" in details and details["image_url"]:
                st.image(details["image_url"], use_container_width=True)
            else:
                st.info(t["no_image"])
        with col2:
            meal_label = t["meals"][meal_key]
            # Handle food names that might not be translated in an external JSON yet
            food_name = details['name'].get(lang, details['name'].get("en", "Unknown")) if isinstance(details['name'], dict) else details['name']
            
            st.markdown(f"**{meal_label}**")
            st.write(f"🍽️ {food_name}")
            st.write(f"🧂 {details['sodium']} mg")
        st.write("---")

    st.write(f"**{t['total_sodium']}:** {total_sodium} mg")
    st.write(f"**{t['total_salt']}:** {round(total_sodium / 400, 2)} g")

    if total_sodium <= 800:
        st.success(t["within_limit"])
    else:
        st.error(t["exceeds_limit"])

# Education Section
st.markdown(f"### {t['tips_title']}")
st.markdown(t["tips"])