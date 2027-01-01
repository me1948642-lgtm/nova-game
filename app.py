import streamlit as st
from huggingface_hub import InferenceClient

st.set_page_config(page_title="مغامرات الظل", page_icon="logo.png")
st.title("🕵️ مغامرات فريق الظل التقني")
st.caption("تطوير: المهندس محمد")

api_key = st.secrets.get("HF_TOKEN", "")
if not api_key:
    st.error("غير موجود HF_TOKEN مفتاح")
    st.stop()

client = InferenceClient(api_key=api_key)

PROMPT = (
    "أنت محرك ألعاب قصص تفاعلية مشوقة. "
    "الأبطال: محمد (قائد الفريق ومبرمج)، نوفا (الذكاء الاصطناعي)، "
    "كريم (الشجاع المرح)، ليلى (فك الشفرات). "
    "القواعد: اكتب باللهجة المصرية المشوقة، اختار نوع المغامرة "
    "والأبطال، اعرض القصة مشهداً بمشهد، وفي نهاية كل مشهد "
    "اعرض 3 اختيارات مرقمة (1، 2، 3) وانتظر رد اللاعب."
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": PROMPT},
        {"role": "user", "content": "ابدأ القصة والمشهد الأول."}
    ]
    res = client.chat.completions.create(
        model="Qwen/Qwen2.5-72B-Instruct",
        messages=st.session_state.messages,
        max_tokens=800
    )
    reply = res.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})

for msg in st.session_state.messages:
    if msg["role"] == "assistant":
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(msg["content"])
    elif msg["role"] == "user" and not msg["content"].startswith("ابدأ"):
        with st.chat_message("user", avatar="🕵️"):
            st.markdown(msg["content"])

user_input = st.chat_input("...اكتب اختيارك (1، 2، 3)")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🕵️"):
        st.markdown(user_input)
    with st.chat_message("assistant", avatar="🤖"):
        res = client.chat.completions.create(
            model="Qwen/Qwen2.5-72B-Instruct",
            messages=st.session_state.messages,
            max_tokens=800
        )
        reply = res.choices[0].message.content
        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

if st.sidebar.button("🔄 قصة جديدة"):
    st.session_state.clear()
    st.rerun()
