import sys
from pathlib import Path
from html import escape

import pandas as pd
import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from chatbot.chatbot_engine import ChatbotEngine


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="የአማርኛ የጤና መረጃ ቻት ቦት",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# ============================================================
# CLINICAL DESIGN
# ============================================================

st.markdown("""

<style>
:root {
    color-scheme: light;
    --primary: #0F766E;
    --text: #0F172A;
    --muted: #334155;
    --background: #F8FAFC;
    --surface: #FFFFFF;
    --mint: #ECFDF5;
}

html, body, [class*="css"] {
    font-family: Arial, "Noto Sans Ethiopic", sans-serif;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: var(--background) !important;
    color: var(--text) !important;
}

[data-testid="stHeader"] {
    background: var(--background) !important;
}

[data-testid="stSidebar"] {
    background: var(--mint) !important;
}

.block-container {
    width: 100%;
    max-width: 940px;
    padding: 2rem 2rem 2.5rem;
}

.stMarkdown,
[data-testid="stMarkdownContainer"] {
    color: var(--text) !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] span,
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: var(--text) !important;
    font-size: 15px;
    font-weight: 600 !important;
    line-height: 1.95;
}

[data-testid="stMarkdownContainer"] strong,
[data-testid="stChatMessage"] strong {
    color: #0B3D39 !important;
    font-weight: 800 !important;
}

[data-testid="stWidgetLabel"] *,
.stCaption,
small {
    color: var(--muted) !important;
}

.health-header {
    background: linear-gradient(135deg, #0F766E, #115E59);
    color: #FFFFFF !important;
    text-align: center;
    padding: 34px 25px;
    border-radius: 20px;
    margin-bottom: 20px;
    box-shadow: 0 5px 20px rgba(15,118,110,.12);
}

.health-title {
    color: #FFFFFF !important;
    font-size: 29px;
    font-weight: 800;
    line-height: 1.7;
    text-align: center;
}

.health-subtitle {
    color: #D1FAE5 !important;
    font-size: 14px;
    font-weight: 600;
    line-height: 2;
    text-align: center;
    margin-top: 8px;
}

.welcome-panel {
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
    border-radius: 18px;
    padding: 25px;
    text-align: center;
    margin: 22px 0;
}

.welcome-heading {
    color: #064E3B !important;
    font-size: 21px;
    font-weight: 800;
    text-align: center;
}

.welcome-description {
    color: #1E293B !important;
    font-size: 15px;
    font-weight: 600;
    line-height: 2;
    text-align: center;
}

.section-label {
    color: #0F5F58 !important;
    text-align: center;
    font-weight: 800;
    margin: 24px 0 12px;
}

[data-testid="stChatMessage"] {
    background: #ECFDF5 !important;
    border: 1px solid #A7F3D0;
    border-radius: 16px;
    padding: 14px 17px;
    color: #0F172A !important;
}

[data-testid="stChatMessage"] * {
    color: #0F172A !important;
}

[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #99D5C8;
    border-radius: 15px;
}

[data-testid="stChatInput"] textarea {
    color: #0F172A !important;
    font-weight: 600 !important;
    background: #FFFFFF !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748B !important;
    opacity: 1;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #0F766E;
    box-shadow: 0 0 0 2px rgba(15,118,110,.15);
}

div.stButton > button {
    background: #FFFFFF !important;
    color: #0F5F58 !important;
    border: 1px solid #99D5C8;
    border-radius: 12px;
    font-weight: 750 !important;
    min-height: 48px;
    transition: all .2s ease;
}

div.stButton > button:hover {
    background: #0F766E !important;
    color: #FFFFFF !important;
    border-color: #0F766E;
}

div.stButton > button:focus {
    border-color: #0F766E;
    box-shadow: 0 0 0 2px rgba(15,118,110,.2);
}

[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #0F172A !important;
    font-weight: 700 !important;
}

.source-panel {
    background: #F1F5F9;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    padding: 12px 15px;
    margin: 8px 0;
}

.source-title {
    color: #0F172A !important;
    font-weight: 800;
    font-size: 14px;
    line-height: 1.8;
}

.source-meta {
    color: #334155 !important;
    font-size: 13px;
    font-weight: 600;
    margin-top: 5px;
}

a {
    color: #0F766E !important;
    font-weight: 700;
}

.health-notice {
    text-align: center;
    color: #334155 !important;
    border-top: 1px solid #CBD5E1;
    margin-top: 28px;
    padding-top: 15px;
    font-size: 13px;
    font-weight: 600;
    line-height: 1.9;
}

@media (max-width: 768px) {
    .block-container {
        max-width: 100%;
        padding: 1rem 1rem 2rem;
    }

    .health-header {
        padding: 24px 15px;
        border-radius: 15px;
    }

    .health-title {
        font-size: 23px;
        line-height: 1.6;
    }

    .welcome-panel {
        padding: 18px 14px;
    }

    [data-testid="stChatMessage"] {
        padding: 12px;
    }
}

@media (max-width: 420px) {
    .block-container {
        padding-left: 0.65rem;
        padding-right: 0.65rem;
    }

    .health-title {
        font-size: 20px;
    }

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stChatMessage"] p {
        font-size: 14px;
    }
}
</style>

""", unsafe_allow_html=True)


# ============================================================
# LOAD PRODUCTION ENGINE AND SOURCE REGISTER
# ============================================================

@st.cache_resource
def load_chatbot():
    return ChatbotEngine(
        project_dir=PROJECT_DIR,
        similarity_threshold=0.875,
        top_k=5
    )


@st.cache_data
def load_sources():
    path = PROJECT_DIR / "data" / "sources.csv"

    df = pd.read_csv(path).fillna("")

    required = {
        "source_id",
        "organization",
        "document_title"
    }

    missing = required - set(df.columns)

    if missing:
        raise ValueError(f"Missing source columns: {missing}")

    records = {}

    for _, row in df.iterrows():
        sid = str(row["source_id"]).strip()

        if sid:
            records[sid] = {
                "title": str(row["document_title"]).strip(),
                "organization": str(row["organization"]).strip(),
                "year": str(row.get("publication_year", "")).strip(),
                "url": str(row.get("url", "")).strip()
            }

    return records


try:
    engine = load_chatbot()
    source_register = load_sources()
except Exception:
    st.error("ስርዓቱን መክፈት አልተቻለም።")
    st.stop()


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_domain" not in st.session_state:
    st.session_state.selected_domain = None


# ============================================================
# HEADER
# ============================================================

header_col, clear_col = st.columns([5, 1])

with header_col:
    st.markdown("""
    <div class="health-header">
        <div class="health-title">
            🩺 የአማርኛ የጤና መረጃ ቻት ቦት
        </div>
        <div class="health-subtitle">
            ስለ ወባ፣ አመጋገብ እና የእናቶች ጤና
            በአማርኛ ጥያቄዎን ይጠይቁ።
        </div>
    </div>
    """, unsafe_allow_html=True)

with clear_col:
    st.write("")
    if st.button("🗑️ አጽዳ", use_container_width=True):
        st.session_state.messages = []
        st.session_state.selected_domain = None
        st.rerun()


# ============================================================
# INTERACTIVE HEALTH CATEGORIES
# ============================================================

domains = [
    ("🦟", "ወባ"),
    ("🥗", "አመጋገብ"),
    ("🤱", "የእናቶች ጤና")
]

columns = st.columns(3)

for col, (emoji, label) in zip(columns, domains):
    with col:
        selected = st.session_state.selected_domain == label

        if st.button(
            f"{emoji} {label}" + (" ✓" if selected else ""),
            key=f"domain_{label}",
            use_container_width=True
        ):
            st.session_state.selected_domain = (
                None if selected else label
            )
            st.rerun()


# ============================================================
# SUGGESTED QUESTIONS
# ============================================================

examples = {
    "ወባ": [
        "ወባ እንዴት ይተላለፋል?",
        "የወባ ምልክቶች ምንድን ናቸው?",
        "ወባን እንዴት መከላከል ይቻላል?"
    ],
    "አመጋገብ": [
        "ጤናማ አመጋገብ ምንድን ነው?",
        "በእርግዝና ወቅት ምን መመገብ ይመከራል?",
        "ሕፃናት ጡት ማጥባት መቼ መጀመር አለባቸው?"
    ],
    "የእናቶች ጤና": [
        "የቅድመ ወሊድ ክትትል ለምን ያስፈልጋል?",
        "በእርግዝና ወቅት ምን የአደጋ ምልክቶች አሉ?",
        "ከወሊድ በኋላ ክትትል ለምን ያስፈልጋል?"
    ]
}

if st.session_state.selected_domain:
    selected_domain = st.session_state.selected_domain

    st.markdown(
        f'<div class="section-label">'
        f'ስለ {escape(selected_domain)} ይጠይቁ'
        f'</div>',
        unsafe_allow_html=True
    )

    question_cols = st.columns(3)

    for index, question in enumerate(examples[selected_domain]):
        with question_cols[index]:
            if st.button(
                question,
                key=f"question_{selected_domain}_{index}",
                use_container_width=True
            ):
                st.session_state.pending_question = question
                st.rerun()


# ============================================================
# WELCOME PANEL
# ============================================================

if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-panel">
        <div class="welcome-heading">
            እንኳን ወደ ጤና መረጃ ቻት ቦት በደህና መጡ!
        </div>
        <div class="welcome-description">
            የጤና ጥያቄዎን በአማርኛ ይጻፉ።
            ስርዓቱ ከተዘጋጀው የጤና መረጃ ስብስብ
            ተዛማጅ መረጃ ይፈልጋል።
        </div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# REAL PUBLICATION REFERENCES
# ============================================================

def display_sources(source_ids):

    records = []

    for sid in source_ids or []:
        record = source_register.get(str(sid).strip())

        if record and (record["title"] or record["organization"]):
            records.append(record)

    if not records:
        return

    with st.expander("📚 የመረጃ ምንጮች", expanded=False):

        st.caption("የዚህ መልስ የተመዘገቡ የማጣቀሻ ምንጮች")

        for index, record in enumerate(records, 1):

            title = escape(
                record["title"] or "የሰነድ ርዕስ አልተመዘገበም"
            )

            organization = escape(record["organization"])
            year = escape(record["year"])

            st.markdown(
                f'<div class="source-panel">'
                f'<div class="source-title">{index}. {title}</div>'
                f'<div class="source-meta">'
                f'{organization}'
                f'{" · " + year if year else ""}'
                f'</div></div>',
                unsafe_allow_html=True
            )

            url = record["url"]

            if url.startswith(("https://", "http://")):
                st.markdown(
                    f"[🔗 ዋናውን ምንጭ ይመልከቱ]({url})"
                )


# ============================================================
# CONVERSATION HISTORY
# ============================================================

for message in st.session_state.messages:

    role = message["role"]

    with st.chat_message(
        role,
        avatar="👤" if role == "user" else "🩺"
    ):
        st.write(message["content"])

        if role == "assistant":
            display_sources(message.get("source_ids", []))


# ============================================================
# CHAT PROCESSING
# ============================================================

pending_question = st.session_state.pop(
    "pending_question", None
)

prompt = st.chat_input("የጤና ጥያቄዎን እዚህ ይጻፉ...")

if pending_question:
    prompt = pending_question

if prompt and prompt.strip():

    query = prompt.strip()

    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    try:
        with st.spinner("የጤና መረጃ በማዘጋጀት ላይ..."):
            result = engine.process(query)

        if result["status"] == "ANSWER":

            assistant_message = {
                "role": "assistant",
                "content": result["answer_am"],
                "source_ids": result["source_ids"]
            }

        elif result["status"] == "ESCALATE":

            assistant_message = {
                "role": "assistant",
                "content": (
                    "⚕️ ይህ ጥያቄ የጤና ባለሙያ "
                    "ግምገማ ሊያስፈልገው ይችላል። "
                    "እባክዎ የጤና ባለሙያን ወይም "
                    "ተገቢውን የአስቸኳይ አገልግሎት "
                    "ያነጋግሩ።"
                )
            }

        elif result["reason"] == "OUT_OF_SCOPE":

            assistant_message = {
                "role": "assistant",
                "content": (
                    "ይቅርታ፣ ይህ ጥያቄ ከቻትቦቱ "
                    "የጤና መረጃ ወሰን ውጭ ነው። "
                    "እባክዎ ስለ ወባ፣ አመጋገብ "
                    "ወይም የእናቶች ጤና ይጠይቁ።"
                )
            }

        else:

            assistant_message = {
                "role": "assistant",
                "content": (
                    "ይቅርታ፣ በቂ የተረጋገጠ "
                    "መረጃ ስለሌለን መልስ "
                    "ማቅረብ አንችልም። "
                    "እባክዎ የጤና ባለሙያን ያማክሩ።"
                )
            }

    except Exception:
        assistant_message = {
            "role": "assistant",
            "content": (
                "ይቅርታ፣ ጥያቄዎን በማስኬድ ላይ "
                "ችግር ተፈጥሯል። እባክዎ እንደገና ይሞክሩ።"
            )
        }

    st.session_state.messages.append(assistant_message)
    st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="health-notice">
    ⚕️ ለአጠቃላይ የጤና ትምህርት ብቻ።
    ለምርመራ ወይም ለሕክምና ውሳኔ ምትክ አይደለም።
    ለአስቸኳይ ምልክቶች የጤና ባለሙያን ያነጋግሩ።
</div>
""", unsafe_allow_html=True)
