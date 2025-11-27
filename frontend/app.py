import streamlit as st
import requests
import base64
import json
import streamlit.components.v1 as components

BASE_URL = "http://127.0.0.1:8001"

st.set_page_config(page_title="AI Business Analyst", layout="wide")

# ------------------------------------------------------
# SESSION INIT
# ------------------------------------------------------
if "session_id" not in st.session_state:
    st.session_state.session_id = "user123"

if "mode" not in st.session_state:
    st.session_state.mode = "basic"

if "history" not in st.session_state:
    st.session_state.history = []

if "input_text" not in st.session_state:
    st.session_state.input_text = ""


# ------------------------------------------------------
# AUTO START
# ------------------------------------------------------
if len(st.session_state.history) == 0:
    try:
        r = requests.get(
            f"{BASE_URL}/chat/start",
            params={"session_id": st.session_state.session_id,
                    "mode": st.session_state.mode}
        )
        data = r.json()
        st.session_state.history.append(("assistant", data["message"]))
    except Exception as e:
        st.error(f"Ошибка при подключении к backend: {e}")

st.title("🤖 AI Business Analyst")
st.write("Сбор бизнес-требований, диаграммы, PDF документация.")


# ------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------
st.sidebar.header("⚙️ Настройки")

mode = st.sidebar.radio("Выберите режим диалога:", ["basic", "deep"], index=0)

if mode != st.session_state.mode:
    st.session_state.mode = mode
    r = requests.get(
        f"{BASE_URL}/chat/start",
        params={"session_id": st.session_state.session_id,
                "mode": st.session_state.mode}
    )
    data = r.json()
    st.session_state.history = [("assistant", data["message"])]
    st.session_state.input_text = ""
    st.rerun()

if st.sidebar.button("Начать диалог заново"):
    r = requests.get(
        f"{BASE_URL}/chat/start",
        params={"session_id": st.session_state.session_id,
                "mode": st.session_state.mode}
    )
    data = r.json()
    st.session_state.history = [("assistant", data["message"])]
    st.session_state.input_text = ""
    st.rerun()


# ------------------------------------------------------
# CHAT WINDOW
# ------------------------------------------------------
st.subheader("💬 Диалог")

for role, msg in st.session_state.history:
    if role == "assistant":
        st.info(msg)
    else:
        st.success(msg)

user_input = st.text_input("Ваш ответ", value=st.session_state.input_text)


# ------------------------------------------------------
# SEND MESSAGE
# ------------------------------------------------------
if st.button("Отправить"):
    if user_input.strip() == "":
        st.warning("Введите сообщение!")
    else:
        st.session_state.history.append(("user", user_input))
        st.session_state.input_text = ""

        try:
            r = requests.post(
                f"{BASE_URL}/chat/message",
                json={"session_id": st.session_state.session_id,
                      "user_message": user_input}
            )
            data = r.json()

            st.session_state.history.append(("assistant", data.get("message", "Ошибка.")))

            if data.get("finished"):
                st.success("Диалог завершён!")

            st.rerun()

        except Exception as e:
            st.error(f"Ошибка запроса: {e}")


# ------------------------------------------------------
# REQUIREMENTS JSON
# ------------------------------------------------------
st.subheader("📄 Requirements JSON")

if st.button("Собрать Requirements JSON"):
    r = requests.post(
        f"{BASE_URL}/requirements/build",
        params={"session_id": st.session_state.session_id}
    )
    st.json(r.json())


# ------------------------------------------------------
# DIAGRAMS
# ------------------------------------------------------
st.subheader("📊 Диаграмма требований")

diagram_type = st.selectbox("Тип диаграммы", ["flowchart", "activity", "usecase"])

if st.button("Сформировать диаграмму"):
    r = requests.post(
        f"{BASE_URL}/requirements/diagram",
        params={"session_id": st.session_state.session_id,
                "diagram_type": diagram_type}
    )
    data = r.json()
    mermaid_code = data["diagram"]["mermaid_code"]

    st.markdown("### 📝 Mermaid-код")
    st.code(mermaid_code, language="mermaid")

    if diagram_type != "usecase":
        st.markdown("### 🎨 Визуальная диаграмма")
        components.html(
            f"""
            <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
            <div class="mermaid" style="overflow: visible; min-height: 1200px;">
                {mermaid_code}
            </div>
            <script>
                mermaid.initialize({{startOnLoad:true, securityLevel:'loose'}});
            </script>
            """,
            height=1600,
            scrolling=True
        )
    else:
        st.info("Use Case диаграмма выводится только текстом.")


# ------------------------------------------------------
# PDF
# ------------------------------------------------------
st.subheader("📄 PDF документ")

if st.button("Сгенерировать PDF"):
    r = requests.post(
        f"{BASE_URL}/requirements/pdf",
        params={"session_id": st.session_state.session_id,
                "diagram_type": "flowchart"}
    )
    data = r.json()

    st.download_button(
        label="📥 Скачать PDF",
        data=base64.b64decode(data["pdf"]),
        file_name=data["filename"],
        mime="application/pdf"
    )


# ------------------------------------------------------
# CONFLUENCE EXPORT
# ------------------------------------------------------
st.subheader("☁️ Публикация в Confluence (Mock)")

if st.button("Отправить документ в Confluence"):
    r = requests.post(
        f"{BASE_URL}/requirements/publish_confluence",
        params={"session_id": st.session_state.session_id}
    )
    if r.json().get("status") == "success":
        st.success("Документ успешно опубликован!")
    else:
        st.error("Ошибка публикации.")
