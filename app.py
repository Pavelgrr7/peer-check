"""
Точка входа PeerCheck: настройка страницы, меню и кнопка выхода.
Каждый экран лежит в отдельном файле в папке screens/, у каждого файла свой ответственный.
Запуск: python -m streamlit run app.py
"""
import streamlit as st

from database import init_db

st.set_page_config(page_title="PeerCheck ТПУ", page_icon="🎓", layout="wide")
init_db()

st.sidebar.markdown("""
<div style="display:flex; align-items:center; gap:10px; padding: 4px 0 14px 0; border-bottom: 2px solid #007A33; margin-bottom: 10px;">
    <svg width="38" height="38" viewBox="0 0 100 100" xmlns="http://w3.org">
        <path d="M15 10 H85 V55 C85 78 50 93 50 93 C50 93 15 78 15 55 Z" fill="#007A33"/>
        <text x="50" y="56" font-family="Arial, sans-serif" font-weight="900" font-size="26" fill="#FFFFFF" text-anchor="middle">ТПУ</text>
    </svg>
    <div>
        <div style="font-weight:700; color:#007A33; font-size:1.08rem; line-height:1.1;">PeerCheck ТПУ</div>
        <div style="font-size:0.75rem; color:#64748B;">Томский политех • 1896</div>
    </div>
</div>
""", unsafe_allow_html=True)

page = st.navigation({
       "Навигация": [
        st.Page("screens/home.py", title="Как это работает", icon="🏠", default=True),
        st.Page("screens/submit.py", title="Сдать лабораторную", icon="📤"),
        st.Page("screens/review.py", title="Проверить чужую работу", icon="🔍"),
        st.Page("screens/my_reviews.py", title="Мой личный кабинет", icon="👤"),
    ],
    "Аккаунт": [
        st.Page("screens/login.py", title="Вход и регистрация", icon="🔐"),
    ],
    "Поддержка": [
        st.Page("screens/help.py", title="Помощь", icon="🆘"),
        st.Page("screens/service_reviews.py", title="Отзывы о сервисе", icon="⭐"),
    ],
})

if "pseudonym" in st.session_state:
    st.sidebar.divider()
    st.sidebar.write(f"Ты вошёл как **{st.session_state['pseudonym']}**")
    if st.sidebar.button("Выйти"):
        del st.session_state["pseudonym"]
        st.rerun()

page.run()

