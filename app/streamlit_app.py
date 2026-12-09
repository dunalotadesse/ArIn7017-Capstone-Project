
import sys
from pathlib import Path

import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from chatbot.chatbot_engine import ChatbotEngine

st.set_page_config(
    page_title="የጤና መረጃ ቻትቦት",
    page_icon="💬",
    layout="centered"
)

@st.cache_resource
def load_chatbot():
    return ChatbotEngine(
        project_dir=PROJECT_DIR,
        similarity_threshold=0.875,
        top_k=5
    )

st.title("💬 የአማርኛ የጤና መረጃ ቻትቦት")

st.write(
    "ስለ ወባ፣ አመጋገብ እና የእናቶች ጤና "
    "አጠቃላይ መረጃ ለማግኘት ጥያቄዎን ያስገቡ።"
)

st.warning(
    "የሙከራ ስርዓት፦ የጤና መረጃዎቹ የክሊኒካዊ "
    "ግምገማና ፈቃድ ሂደት እየተካሄደባቸው ነው። "
    "ይህ ስርዓት ለምርመራ ወይም ለሕክምና ምክር "
    "አይውልም።"
)

st.info(
    "ለአስቸኳይ የጤና ችግኝ ወይም ለከባድ ምልክቶች "
    "በቀጥታ የጤና ባለሙያን ያነጋግሩ።"
)

try:
    engine = load_chatbot()
except Exception as exc:
    st.error("ስርዓቱን መክፈት አልተቻለም።")
    st.exception(exc)
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("ጥያቄዎን እዚህ ይጻፉ...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("ጥያቄዎ እየተመረመረ ነው..."):
            result = engine.process(prompt)

        if result["status"] == "ANSWER":
            response = result["answer_am"]
            st.write(response)
            st.caption(
                "የጥያቄ መለያ: "
                + str(result["faq_id"])
                + " | ምንጭ: "
                + ", ".join(result["source_ids"])
            )

        elif result["status"] == "ESCALATE":
            response = (
                "ይህ ጥያቄ ፈጣን የጤና ባለሙያ "
                "ግምገማ ሊያስፈልገው ይችላል። "
                "እባክዎ የጤና ባለሙያን ወይም "
                "ተገቢውን የአስቸኳይ አገልግሎት "
                "ያነጋግሩ።"
            )
            st.warning(response)

        elif result["reason"] == "OUT_OF_SCOPE":
            response = (
                "ይቅርታ፣ ይህ ጥያቄ ከቻትቦቱ "
                "የጤና መረጃ ወሰን ውጭ ነው።"
            )
            st.info(response)

        elif result["reason"] == "FAQ_NOT_APPROVED":
            response = (
                "ይቅርታ፣ ለዚህ ጥያቄ ያለው "
                "መረጃ የክሊኒካዊ ፈቃድ ሂደት "
                "ስላላጠናቀቀ መልስ ማቅረብ "
                "አንችልም። እባክዎ የጤና "
                "ባለሙያን ያማክሩ።"
            )
            st.warning(response)

        else:
            response = (
                "ይቅርታ፣ በቂ የተረጋገጠ "
                "መረጃ ስለሌለን መልስ "
                "ማቅረብ አንችልም።"
            )
            st.info(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

if st.button("ውይይቱን አጽዳ"):
    st.session_state.messages = []
    st.rerun()

st.divider()
st.caption(
    "የምርምር ፕሮጀክት | "
    "የአማርኛ የሕዝብ ጤና መረጃ"
)
