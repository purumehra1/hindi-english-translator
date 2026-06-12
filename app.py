"""
Hindi to English Translator & Learning Studio
---------------------------------------------
A fully offline, no-API-key Streamlit app for translating, transliterating,
and learning Hindi. All data is built-in (a curated bilingual dictionary,
phrasebook, and number system), so the app runs anywhere with zero setup.
"""

import difflib
import random

import pandas as pd
import streamlit as st

# Each entry: english, hindi (Devanagari), roman (transliteration), category
DICTIONARY = [
    # Greetings & social
    ("hello", "नमस्ते", "namaste", "greetings"),
    ("goodbye", "अलविदा", "alvida", "greetings"),
    ("thank you", "धन्यवाद", "dhanyavaad", "greetings"),
    ("please", "कृपया", "kripya", "greetings"),
    ("sorry", "माफ़ करें", "maaf karein", "greetings"),
    ("welcome", "स्वागत है", "swaagat hai", "greetings"),
    ("yes", "हाँ", "haan", "greetings"),
    ("no", "नहीं", "nahin", "greetings"),
    ("good morning", "सुप्रभात", "suprabhaat", "greetings"),
    ("good night", "शुभ रात्रि", "shubh raatri", "greetings"),
    ("how are you", "आप कैसे हैं", "aap kaise hain", "greetings"),
    # People & family
    ("friend", "दोस्त", "dost", "people"),
    ("mother", "माँ", "maa", "people"),
    ("father", "पिता", "pita", "people"),
    ("brother", "भाई", "bhai", "people"),
    ("sister", "बहन", "bahan", "people"),
    ("son", "बेटा", "beta", "people"),
    ("daughter", "बेटी", "beti", "people"),
    ("child", "बच्चा", "baccha", "people"),
    ("man", "आदमी", "aadmi", "people"),
    ("woman", "औरत", "aurat", "people"),
    ("teacher", "शिक्षक", "shikshak", "people"),
    ("doctor", "डॉक्टर", "doctor", "people"),
    ("name", "नाम", "naam", "people"),
    # Common verbs
    ("to eat", "खाना", "khaana", "verbs"),
    ("to drink", "पीना", "peena", "verbs"),
    ("to go", "जाना", "jaana", "verbs"),
    ("to come", "आना", "aana", "verbs"),
    ("to see", "देखना", "dekhna", "verbs"),
    ("to speak", "बोलना", "bolna", "verbs"),
    ("to do", "करना", "karna", "verbs"),
    ("to sleep", "सोना", "sona", "verbs"),
    ("to read", "पढ़ना", "padhna", "verbs"),
    ("to write", "लिखना", "likhna", "verbs"),
    ("to give", "देना", "dena", "verbs"),
    ("to take", "लेना", "lena", "verbs"),
    ("to understand", "समझना", "samajhna", "verbs"),
    # Food & drink
    ("water", "पानी", "paani", "food"),
    ("milk", "दूध", "doodh", "food"),
    ("tea", "चाय", "chai", "food"),
    ("bread", "रोटी", "roti", "food"),
    ("rice", "चावल", "chaawal", "food"),
    ("vegetable", "सब्ज़ी", "sabzi", "food"),
    ("fruit", "फल", "phal", "food"),
    ("sugar", "चीनी", "cheeni", "food"),
    ("salt", "नमक", "namak", "food"),
    ("sweet", "मीठा", "meetha", "food"),
    ("spicy", "तीखा", "teekha", "food"),
    # Travel & places
    ("home", "घर", "ghar", "places"),
    ("city", "शहर", "shahar", "places"),
    ("village", "गाँव", "gaon", "places"),
    ("road", "सड़क", "sadak", "places"),
    ("market", "बाज़ार", "bazaar", "places"),
    ("station", "स्टेशन", "station", "places"),
    ("airport", "हवाई अड्डा", "hawai adda", "places"),
    ("hospital", "अस्पताल", "aspataal", "places"),
    ("school", "विद्यालय", "vidyaalay", "places"),
    ("shop", "दुकान", "dukaan", "places"),
    ("left", "बायाँ", "baayan", "places"),
    ("right", "दायाँ", "daayan", "places"),
    # Time & nature
    ("day", "दिन", "din", "time"),
    ("night", "रात", "raat", "time"),
    ("today", "आज", "aaj", "time"),
    ("tomorrow", "कल", "kal", "time"),
    ("now", "अभी", "abhi", "time"),
    ("time", "समय", "samay", "time"),
    ("sun", "सूरज", "sooraj", "nature"),
    ("moon", "चाँद", "chaand", "nature"),
    ("sky", "आसमान", "aasmaan", "nature"),
    ("rain", "बारिश", "baarish", "nature"),
    ("tree", "पेड़", "ped", "nature"),
    # Adjectives & feelings
    ("good", "अच्छा", "accha", "adjectives"),
    ("bad", "बुरा", "bura", "adjectives"),
    ("big", "बड़ा", "bada", "adjectives"),
    ("small", "छोटा", "chhota", "adjectives"),
    ("hot", "गरम", "garam", "adjectives"),
    ("cold", "ठंडा", "thanda", "adjectives"),
    ("new", "नया", "naya", "adjectives"),
    ("old", "पुराना", "purana", "adjectives"),
    ("beautiful", "सुंदर", "sundar", "adjectives"),
    ("happy", "खुश", "khush", "feelings"),
    ("sad", "उदास", "udaas", "feelings"),
    ("love", "प्यार", "pyaar", "feelings"),
    # Colours
    ("red", "लाल", "laal", "colours"),
    ("green", "हरा", "hara", "colours"),
    ("blue", "नीला", "neela", "colours"),
    ("yellow", "पीला", "peela", "colours"),
    ("black", "काला", "kaala", "colours"),
    ("white", "सफ़ेद", "safed", "colours"),
]

# Common ready-made phrases grouped by situation (dict([...]) avoids brace literals)
PHRASEBOOK = dict([
    ("Greetings & Basics", [
        ("Hello, how are you?", "नमस्ते, आप कैसे हैं?", "namaste, aap kaise hain?"),
        ("I am fine, thank you.", "मैं ठीक हूँ, धन्यवाद।", "main theek hoon, dhanyavaad."),
        ("What is your name?", "आपका नाम क्या है?", "aapka naam kya hai?"),
        ("My name is...", "मेरा नाम ... है।", "mera naam ... hai."),
        ("Nice to meet you.", "आपसे मिलकर खुशी हुई।", "aapse milkar khushi hui."),
        ("See you later.", "फिर मिलेंगे।", "phir milenge."),
    ]),
    ("Getting Around", [
        ("Where is the station?", "स्टेशन कहाँ है?", "station kahaan hai?"),
        ("How much is the ticket?", "टिकट कितने का है?", "ticket kitne ka hai?"),
        ("Please stop here.", "कृपया यहाँ रोकें।", "kripya yahaan rokein."),
        ("Go straight.", "सीधे जाइए।", "seedhe jaaiye."),
        ("Turn left or right.", "बाएँ या दाएँ मुड़िए।", "baayen ya daayen mudiye."),
        ("I am lost.", "मैं रास्ता भटक गया हूँ।", "main raasta bhatak gaya hoon."),
    ]),
    ("Shopping & Money", [
        ("How much is this?", "यह कितने का है?", "yah kitne ka hai?"),
        ("It is too expensive.", "यह बहुत महँगा है।", "yah bahut mehnga hai."),
        ("Can you lower the price?", "क्या आप दाम कम कर सकते हैं?", "kya aap daam kam kar sakte hain?"),
        ("I will take this.", "मैं यह लूँगा।", "main yah loonga."),
        ("Do you accept cards?", "क्या आप कार्ड लेते हैं?", "kya aap card lete hain?"),
    ]),
    ("Food & Dining", [
        ("I am hungry.", "मुझे भूख लगी है।", "mujhe bhookh lagi hai."),
        ("The menu, please.", "कृपया मेन्यू दीजिए।", "kripya menu deejiye."),
        ("Not too spicy, please.", "ज़्यादा तीखा न हो, कृपया।", "zyaada teekha na ho, kripya."),
        ("The food is delicious.", "खाना बहुत स्वादिष्ट है।", "khaana bahut swaadisht hai."),
        ("The bill, please.", "कृपया बिल लाइए।", "kripya bill laaiye."),
    ]),
    ("Emergencies", [
        ("Help!", "मदद!", "madad!"),
        ("Call a doctor.", "डॉक्टर को बुलाइए।", "doctor ko bulaaiye."),
        ("I need help.", "मुझे मदद चाहिए।", "mujhe madad chahiye."),
        ("Where is the hospital?", "अस्पताल कहाँ है?", "aspataal kahaan hai?"),
        ("I do not understand.", "मुझे समझ नहीं आया।", "mujhe samajh nahin aaya."),
    ]),
])

# Hindi (Devanagari) digits, built without brace literals
HINDI_DIGITS = dict(zip("0123456789", "०१२३४५६७८९"))

# Number words 0-20
NUMBER_WORDS = [
    ("0", "शून्य", "shunya"), ("1", "एक", "ek"), ("2", "दो", "do"),
    ("3", "तीन", "teen"), ("4", "चार", "chaar"), ("5", "पाँच", "paanch"),
    ("6", "छह", "chhah"), ("7", "सात", "saat"), ("8", "आठ", "aath"),
    ("9", "नौ", "nau"), ("10", "दस", "das"), ("11", "ग्यारह", "gyaarah"),
    ("12", "बारह", "baarah"), ("13", "तेरह", "terah"), ("14", "चौदह", "chaudah"),
    ("15", "पंद्रह", "pandrah"), ("16", "सोलह", "solah"), ("17", "सत्रह", "satrah"),
    ("18", "अठारह", "athaarah"), ("19", "उन्नीस", "unnees"), ("20", "बीस", "bees"),
]

# Devanagari -> Roman map (best-effort), built with dict([...]) to avoid braces
DEVA_TO_ROMAN = dict([
    ("अ", "a"), ("आ", "aa"), ("इ", "i"), ("ई", "ee"), ("उ", "u"), ("ऊ", "oo"),
    ("ए", "e"), ("ऐ", "ai"), ("ओ", "o"), ("औ", "au"),
    ("क", "k"), ("ख", "kh"), ("ग", "g"), ("घ", "gh"), ("ङ", "n"),
    ("च", "ch"), ("छ", "chh"), ("ज", "j"), ("झ", "jh"), ("ञ", "n"),
    ("ट", "t"), ("ठ", "th"), ("ड", "d"), ("ढ", "dh"), ("ण", "n"),
    ("त", "t"), ("थ", "th"), ("द", "d"), ("ध", "dh"), ("न", "n"),
    ("प", "p"), ("फ", "ph"), ("ब", "b"), ("भ", "bh"), ("म", "m"),
    ("य", "y"), ("र", "r"), ("ल", "l"), ("व", "v"), ("श", "sh"),
    ("ष", "sh"), ("स", "s"), ("ह", "h"), ("ळ", "l"),
    # vowel signs (matras)
    ("ा", "aa"), ("ि", "i"), ("ी", "ee"), ("ु", "u"), ("ू", "oo"),
    ("े", "e"), ("ै", "ai"), ("ो", "o"), ("ौ", "au"),
    ("ं", "n"), ("ँ", "n"), ("ः", "h"), ("ृ", "ri"), ("्", ""),
    ("।", "."), (" ", " "),
])

CONSONANTS = set("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ")
MATRAS = "ािीुूेैोौंँः्ृ"
CATEGORIES = sorted(set(row[3] for row in DICTIONARY))


@st.cache_data
def get_dataframe():
    return pd.DataFrame(DICTIONARY, columns=["english", "hindi", "roman", "category"])


def translate(query, direction):
    """Return (list of (english, hindi, roman) matches, exact_flag)."""
    query = query.strip().lower()
    if not query:
        return [], False

    df = get_dataframe()
    rows = df.to_dict("records")

    exact, subs = [], []
    for r in rows:
        eng = r["english"].lower()
        rom = r["roman"].lower()
        hin = r["hindi"]
        if direction == "English to Hindi":
            if query == eng:
                exact.append(r)
            elif query in eng:
                subs.append(r)
        else:
            if query == rom or query == hin:
                exact.append(r)
            elif query in rom or query in hin:
                subs.append(r)

    def pack(items):
        return [(r["english"], r["hindi"], r["roman"]) for r in items]

    if exact:
        return pack(exact), True
    if subs:
        return pack(subs[:8]), False

    pool = [r["english"].lower() for r in rows] if direction == "English to Hindi" \
        else [r["roman"].lower() for r in rows]
    close = difflib.get_close_matches(query, pool, n=5, cutoff=0.5)
    idx = [pool.index(c) for c in close]
    return pack([rows[i] for i in idx]), False


def transliterate_to_roman(text):
    """Best-effort Devanagari -> Roman transliteration."""
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch in DEVA_TO_ROMAN:
            out.append(DEVA_TO_ROMAN[ch])
            if ch in CONSONANTS:
                nxt = text[i + 1] if i + 1 < len(text) else ""
                if nxt not in MATRAS:
                    out.append("a")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def to_hindi_numerals(text):
    return "".join(HINDI_DIGITS.get(c, c) for c in text)

# --------------------------------------------------------------------------- #
#  Streamlit UI
# --------------------------------------------------------------------------- #

st.set_page_config(page_title="Hindi to English Translator", page_icon="🪔", layout="wide")

st.title("🪔 Hindi to English Translator & Learning Studio")
st.caption("100% offline · no API keys · built-in dictionary, phrasebook & quizzes")

_df = get_dataframe()

with st.sidebar:
    st.header("About")
    st.write(
        "A self-contained Hindi learning tool. Everything - the dictionary, "
        "phrasebook, transliteration and quizzes - runs locally with no "
        "internet or API key required."
    )
    st.metric("Dictionary entries", len(_df))
    st.metric("Phrasebook phrases", sum(len(v) for v in PHRASEBOOK.values()))
    st.metric("Categories", len(CATEGORIES))
    st.divider()
    st.write("**Tip:** transliteration is best-effort and meant as a learning aid.")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["🔁 Translator", "💬 Phrasebook", "✍️ Transliterate", "🎓 Learn & Quiz", "📖 Dictionary"]
)

# ----------------------------- Tab 1: Translator --------------------------- #
with tab1:
    st.subheader("Translate a word or short phrase")
    col1, col2 = st.columns([3, 2])
    with col1:
        query = st.text_input("Enter a word", placeholder="e.g. water, thank you, paani")
    with col2:
        direction = st.radio("Direction", ["English to Hindi", "Hindi to English"])

    if query:
        results, exact = translate(query, direction)
        if not results:
            st.warning("No match found. Try another word or browse the Dictionary tab.")
        else:
            if not exact:
                st.info("No exact match - showing the closest entries.")
            for eng, hin, rom in results:
                with st.container(border=True):
                    c1, c2, c3 = st.columns(3)
                    c1.markdown(f"**English**\n\n{eng}")
                    c2.markdown(f"**Hindi**\n\n<span style='font-size:1.6rem'>{hin}</span>",
                                unsafe_allow_html=True)
                    c3.markdown(f"**Pronunciation**\n\n*{rom}*")
    else:
        st.info("Type something above to translate. Try water, hello, or dost.")

# ----------------------------- Tab 2: Phrasebook --------------------------- #
with tab2:
    st.subheader("Common phrases for real situations")
    situation = st.selectbox("Choose a situation", list(PHRASEBOOK.keys()))
    st.write("")
    for eng, hin, rom in PHRASEBOOK[situation]:
        with st.container(border=True):
            st.markdown(f"**{eng}**")
            st.markdown(f"<span style='font-size:1.4rem'>{hin}</span>",
                        unsafe_allow_html=True)
            st.caption(f"🔊 {rom}")

# --------------------------- Tab 3: Transliterate -------------------------- #
with tab3:
    st.subheader("Devanagari to Roman (Hinglish)")
    deva = st.text_area("Paste Hindi (Devanagari) text", placeholder="नमस्ते दोस्त")
    if deva.strip():
        st.markdown("**Roman transliteration:**")
        st.success(transliterate_to_roman(deva))

    st.divider()
    st.subheader("Hindi numbers")
    num = st.text_input("Enter a number (digits)", value="2026")
    if num.strip():
        st.markdown(f"**Devanagari numerals:** <span style='font-size:1.6rem'>"
                    f"{to_hindi_numerals(num)}</span>", unsafe_allow_html=True)

    with st.expander("Number words (0 to 20)"):
        ndf = pd.DataFrame(NUMBER_WORDS, columns=["Number", "Hindi", "Roman"])
        st.dataframe(ndf, use_container_width=True, hide_index=True)

# --------------------------- Tab 4: Learn & Quiz --------------------------- #
with tab4:
    st.subheader("Learn & test yourself")
    mode = st.radio("Mode", ["🃏 Flashcards", "📝 Quiz"], horizontal=True)
    df = get_dataframe()

    if mode == "🃏 Flashcards":
        cat = st.selectbox("Category", ["all"] + CATEGORIES, key="flash_cat")
        pool = df if cat == "all" else df[df["category"] == cat]
        pool = pool.reset_index(drop=True)

        if "flash_idx" not in st.session_state:
            st.session_state.flash_idx = 0
        if "flash_show" not in st.session_state:
            st.session_state.flash_show = False

        st.session_state.flash_idx %= len(pool)
        row = pool.iloc[st.session_state.flash_idx]

        with st.container(border=True):
            st.markdown(f"### {row['english']}")
            if st.session_state.flash_show:
                st.markdown(f"<span style='font-size:2rem'>{row['hindi']}</span>",
                            unsafe_allow_html=True)
                st.caption(f"🔊 {row['roman']}  ·  {row['category']}")
            else:
                st.caption("Tap Reveal to see the Hindi translation.")

        b1, b2, b3 = st.columns(3)
        if b1.button("👁 Reveal", use_container_width=True):
            st.session_state.flash_show = True
        if b2.button("➡️ Next", use_container_width=True):
            st.session_state.flash_idx += 1
            st.session_state.flash_show = False
            st.rerun()
        if b3.button("🔀 Shuffle", use_container_width=True):
            st.session_state.flash_idx = random.randrange(len(pool))
            st.session_state.flash_show = False
            st.rerun()

    else:
        if "quiz" not in st.session_state:
            st.session_state.quiz = None
            st.session_state.score = 0
            st.session_state.q_count = 0

        def new_question():
            r = df.sample(1).iloc[0]
            wrong = df[df["english"] != r["english"]].sample(3)
            options = wrong["hindi"].tolist() + [r["hindi"]]
            random.shuffle(options)
            st.session_state.quiz = dict(
                english=r["english"], answer=r["hindi"],
                roman=r["roman"], options=options,
            )

        if st.session_state.quiz is None:
            new_question()

        q = st.session_state.quiz
        st.markdown(f"**Score:** {st.session_state.score} / {st.session_state.q_count}")
        st.markdown(f"### What is **{q['english']}** in Hindi?")
        choice = st.radio("Choose:", q["options"], key=f"q_{st.session_state.q_count}")

        c1, c2 = st.columns(2)
        if c1.button("✅ Submit answer", use_container_width=True):
            st.session_state.q_count += 1
            if choice == q["answer"]:
                st.session_state.score += 1
                st.success(f"Correct! {q['answer']} ({q['roman']})")
            else:
                st.error(f"Not quite - the answer is {q['answer']} ({q['roman']}).")
        if c2.button("➡️ Next question", use_container_width=True):
            new_question()
            st.rerun()

        if st.button("🔄 Reset score"):
            st.session_state.score = 0
            st.session_state.q_count = 0
            new_question()
            st.rerun()

# --------------------------- Tab 5: Dictionary ----------------------------- #
with tab5:
    st.subheader("Browse the full dictionary")
    df = get_dataframe()
    c1, c2 = st.columns([2, 1])
    with c1:
        search = st.text_input("Search (English, Hindi or roman)", key="dict_search")
    with c2:
        cat = st.selectbox("Filter by category", ["all"] + CATEGORIES, key="dict_cat")

    view = df.copy()
    if cat != "all":
        view = view[view["category"] == cat]
    if search.strip():
        s = search.strip().lower()
        mask = (
            view["english"].str.lower().str.contains(s)
            | view["roman"].str.lower().str.contains(s)
            | view["hindi"].str.contains(search.strip())
        )
        view = view[mask]

    st.caption(f"Showing {len(view)} of {len(_df)} entries")
    st.dataframe(
        view.rename(columns=dict(
            english="English", hindi="Hindi",
            roman="Pronunciation", category="Category",
        )),
        use_container_width=True,
        hide_index=True,
    )

    st.download_button(
        "⬇️ Download dictionary (CSV)",
        view.to_csv(index=False).encode("utf-8"),
        file_name="hindi_english_dictionary.csv",
        mime="text/csv",
    )
