import streamlit as st
from deep_translator import GoogleTranslator
import io
import base64
from gtts import gTTS

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ClearTongue — Translator",
    page_icon="🗣️",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.stApp {
    background: #07111f;
    background-image:
        radial-gradient(ellipse 80% 50% at 15% 10%, rgba(6,182,212,0.11) 0%, transparent 60%),
        radial-gradient(ellipse 55% 40% at 85% 85%, rgba(139,92,246,0.10) 0%, transparent 55%);
    min-height: 100vh;
}
.main-title {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 2.9rem;
    background: linear-gradient(105deg, #22d3ee, #a78bfa 50%, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-align: center;
    letter-spacing: -1.5px;
    margin-bottom: 0;
}
.sub-title {
    text-align: center;
    color: #475569;
    font-size: 0.9rem;
    font-weight: 300;
    margin-bottom: 1rem;
}
.my-badge {
    display: inline-block;
    background: rgba(6,182,212,0.1);
    border: 1px solid rgba(6,182,212,0.28);
    color: #22a8ee;
    font-size: 0.71rem;
    font-weight: 600;
    padding: 3px 14px;
    border-radius: 20px;
    letter-spacing: 0.07em;
    text-transform: uppercase;
}
.dev-name { 
        text-align: center;
        color: #e2e8f0;
        margin-bottom: 2rem; }

.panel-label {
    font-family: 'Syne', sans-serif;
    font-size: 0.71rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.13em;
    color: #475569;
    margin-bottom: 0.5rem;
}
.stTextArea textarea {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 14px !important;
    color: #e2e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1.02rem !important;
    line-height: 1.75 !important;
    resize: vertical !important;
}
.stTextArea textarea:focus {
    border-color: rgba(34,211,238,0.4) !important;
    box-shadow: 0 0 0 3px rgba(6,182,212,0.1) !important;
}
.stTextArea textarea::placeholder { color: #1e3a4a !important; }
.stSelectbox > div > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.09) !important;
    border-radius: 11px !important;
    color: #cbd5e1 !important;
    font-size: 0.91rem !important;
}
label {
    color: #475569 !important;
    font-size: 0.74rem !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.09em !important;
}
.stButton > button {
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    border-radius: 12px !important;
    padding: 0.6rem 1.5rem !important;
    transition: all 0.22s ease !important;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #0891b2, #7c3aed) !important;
    color: white !important;
    border: none !important;
    box-shadow: 0 4px 18px rgba(8,145,178,0.3) !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px rgba(8,145,178,0.45) !important;
}
.result-box {
    background: rgba(6,182,212,0.04);
    border: 1px solid rgba(6,182,212,0.15);
    border-radius: 14px;
    padding: 1.3rem 1.5rem;
    font-size: 1.05rem;
    color: #e2e8f0;
    line-height: 1.8;
    min-height: 165px;
    white-space: pre-wrap;
    word-break: break-word;
}
.detected-badge {
    display: inline-block;
    background: rgba(52,211,153,0.08);
    border: 1px solid rgba(52,211,153,0.25);
    color: #34d399;
    font-size: 0.73rem;
    padding: 3px 12px;
    border-radius: 20px;
    margin-bottom: 0.7rem;
    font-weight: 500;
}
.char-count {
    text-align: right;
    font-size: 0.76rem;
    margin-top: -0.7rem;
    margin-bottom: 0.5rem;
}
.swap-wrap {
    display: flex; align-items: flex-end;
    justify-content: center; padding-bottom: 4px;
}
hr { border-color: rgba(255,255,255,0.06) !important; margin: 1.2rem 0 !important; }
.stAlert { border-radius: 12px !important; font-family: 'DM Sans', sans-serif !important; }
.info-box {
    background: rgba(52,211,153,0.05);
    border: 1px solid rgba(52,211,153,0.18);
    border-radius: 14px;
    padding: 1rem 1.4rem;
    margin-bottom: 1.5rem;
    font-size: 0.88rem;
    color: #94a3b8;
    line-height: 1.7;
}
            
</style>
""", unsafe_allow_html=True)

# ── Language list ─────────────────────────────────────────────────────────────
# deep-translator uses Google Translate language codes
LANGUAGES = {
    "Auto Detect":           "auto",
    "Afrikaans":             "af",
    "Albanian":              "sq",
    "Amharic":               "am",
    "Arabic":                "ar",
    "Armenian":              "hy",
    "Azerbaijani":           "az",
    "Basque":                "eu",
    "Belarusian":            "be",
    "Bengali":               "bn",
    "Bosnian":               "bs",
    "Bulgarian":             "bg",
    "Catalan":               "ca",
    "Chinese (Simplified)":  "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Croatian":              "hr",
    "Czech":                 "cs",
    "Danish":                "da",
    "Dutch":                 "nl",
    "English":               "en",
    "Estonian":              "et",
    "Filipino":              "tl",
    "Finnish":               "fi",
    "French":                "fr",
    "Galician":              "gl",
    "Georgian":              "ka",
    "German":                "de",
    "Greek":                 "el",
    "Gujarati":              "gu",
    "Haitian Creole":        "ht",
    "Hebrew":                "he",
    "Hindi":                 "hi",
    "Hungarian":             "hu",
    "Icelandic":             "is",
    "Indonesian":            "id",
    "Irish":                 "ga",
    "Italian":               "it",
    "Japanese":              "ja",
    "Kannada":               "kn",
    "Kazakh":                "kk",
    "Korean":                "ko",
    "Latvian":               "lv",
    "Lithuanian":            "lt",
    "Macedonian":            "mk",
    "Malay":                 "ms",
    "Malayalam":             "ml",
    "Maltese":               "mt",
    "Marathi":               "mr",
    "Mongolian":             "mn",
    "Nepali":                "ne",
    "Norwegian":             "no",
    "Pashto":                "ps",
    "Persian":               "fa",
    "Polish":                "pl",
    "Portuguese (Brazil)":   "pt",
    "Punjabi":               "pa",
    "Romanian":              "ro",
    "Russian":               "ru",
    "Serbian":               "sr",
    "Sinhala":               "si",
    "Slovak":                "sk",
    "Slovenian":             "sl",
    "Somali":                "so",
    "Spanish":               "es",
    "Swahili":               "sw",
    "Swedish":               "sv",
    "Tamil":                 "ta",
    "Telugu":                "te",
    "Thai":                  "th",
    "Turkish":               "tr",
    "Ukrainian":             "uk",
    "Urdu":                  "ur",
    "Uzbek":                 "uz",
    "Vietnamese":            "vi",
    "Welsh":                 "cy",
    "Zulu":                  "zu",
}

TTS_SUPPORTED = {
    "af","ar","bn","bs","ca","cs","cy","da","de","el","en","es","et","fi","fr",
    "gu","hi","hr","hu","id","is","it","ja","kn","ko","lv","mk","ml","mr","nl",
    "no","pl","pt","ro","ru","sk","sq","sr","sv","sw","ta","te","th","tl","tr",
    "uk","ur","vi","zh-CN","zh-TW",
}

lang_names     = list(LANGUAGES.keys())
tgt_lang_names = [n for n in lang_names if n != "Auto Detect"]

# ── Translation function ──────────────────────────────────────────────────────
def translate_text(text: str, target_code: str, source_code: str = "auto"):
    """Translate text using Google Translate via deep-translator.
    """
    translator = GoogleTranslator(source=source_code, target=target_code)
    translated = translator.translate(text)
    return translated

# ── Session state ─────────────────────────────────────────────────────────────
for k, v in {
    "translation": "",
    "src_lang":    "English",
    "tgt_lang":    "Auto Detect",
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<h1 class="main-title">🗣️ ClearTongue</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Speak clearly in any language — instant, free, effortless translation</p>', unsafe_allow_html=True)
st.markdown('<div class="dev-name"><span class="my-badge">Developed by ABDUL MAJID</span></div>', unsafe_allow_html=True)

st.markdown("""
<div class="info-box">
    ✅ <b>No API key, no signup, zero configuration</b> — works immediately<br>
    ⚡ <b>Fast</b> — uses Google's servers, accessible worldwide including Pakistan<br>
</div>
""", unsafe_allow_html=True)

# ── Language selectors ────────────────────────────────────────────────────────
c1, c2, c3 = st.columns([5, 1, 5])

with c1:
    source_lang = st.selectbox("Source Language", lang_names,
                               index=lang_names.index(st.session_state.src_lang))
with c2:
    st.markdown('<div class="swap-wrap">', unsafe_allow_html=True)
    if st.button("⇄", help="Swap languages"):
        if st.session_state.src_lang != "Auto Detect":
            st.session_state.src_lang, st.session_state.tgt_lang = (
                st.session_state.tgt_lang,
                st.session_state.src_lang,
            )
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

with c3:
    tgt_idx     = tgt_lang_names.index(st.session_state.tgt_lang) if st.session_state.tgt_lang in tgt_lang_names else 0
    target_lang = st.selectbox("Target Language", tgt_lang_names, index=tgt_idx)

st.session_state.src_lang = source_lang
st.session_state.tgt_lang = target_lang

st.markdown("---")

# ── Main panels ───────────────────────────────────────────────────────────────
left, right = st.columns(2, gap="large")

with left:
    st.markdown('<p class="panel-label">✏️ &nbsp;Original Text</p>', unsafe_allow_html=True)
    input_text = st.text_area(
        "input",
        placeholder="Type or paste your text here…",
        height=230,
        label_visibility="collapsed",
    )
    n     = len(input_text)
    color = "#ef4444" if n > 4800 else ("#f59e0b" if n > 4000 else "#334155")
    st.markdown(f'<p class="char-count" style="color:{color}">{n:,} / 5,000</p>',
                unsafe_allow_html=True)
    translate_clicked = st.button("Translate →", use_container_width=True, type="primary")

with right:
    st.markdown('<p class="panel-label">🌍 &nbsp;Translation</p>', unsafe_allow_html=True)

    translation = st.session_state.translation
    st.markdown(
        f'<div class="result-box">'
        f'{translation if translation else "<span style=\'color:#1a3344;font-style:italic\'>Translation will appear here…</span>"}'
        f'</div>',
        unsafe_allow_html=True,
    )

    if translation:
        st.markdown("")
        a1, a2, a3 = st.columns(3)

        with a1:
            st.components.v1.html(f"""
            <button id="cpbtn" onclick="docp()"
                style="width:100%;padding:0.48rem 0;border-radius:10px;
                       background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);
                       color:#94a3b8;font-size:0.85rem;cursor:pointer;
                       font-family:sans-serif;transition:all .2s">
                📋 Copy
            </button>
            <script>
            function docp() {{
                navigator.clipboard.writeText({repr(translation)}).then(() => {{
                    var b = document.getElementById('cpbtn');
                    b.innerText = '✅ Copied!'; b.style.color = '#34d399';
                    setTimeout(() => {{ b.innerText = '📋 Copy'; b.style.color = '#94a3b8'; }}, 2000);
                }});
            }}
            </script>
            """, height=42)

        with a2:
            if st.button("🗑️ Clear", use_container_width=True):
                st.session_state.translation = ""
                st.rerun()

        with a3:
            tgt_code      = LANGUAGES[target_lang]
            tts_available = tgt_code in TTS_SUPPORTED
            if st.button("🔊 Listen", use_container_width=True, disabled=not tts_available,
                         help="Listen to translation" if tts_available else "TTS not available for this language"):
                try:
                    tts = gTTS(text=translation, lang=tgt_code)
                    buf = io.BytesIO()
                    tts.write_to_fp(buf)
                    buf.seek(0)
                    b64 = base64.b64encode(buf.read()).decode()
                    st.markdown(
                        f'<audio autoplay controls style="width:100%;margin-top:8px;border-radius:8px">'
                        f'<source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>',
                        unsafe_allow_html=True,
                    )
                except Exception as e:
                    st.warning(f"TTS error: {e}")

# ── Translation trigger ───────────────────────────────────────────────────────
if translate_clicked:
    if not input_text.strip():
        st.warning("⚠️ Please enter some text to translate.")
    elif len(input_text) > 5000:
        st.error("❌ Text exceeds 5,000 characters. Please shorten it.")
    elif source_lang != "Auto Detect" and source_lang == target_lang:
        st.info("ℹ️ Source and target languages are the same.")
    else:
        with st.spinner("Translating…"):
            try:
                result = translate_text(
                    input_text,
                    LANGUAGES[target_lang],
                    LANGUAGES[source_lang],
                )
                st.session_state.translation = result
                st.rerun()
            except Exception as e:
                st.error(f"Translation failed: {e}")
