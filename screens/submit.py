import streamlit as st

from database import add_submission
from roulette import save_uploaded_pdf

if "pseudonym" not in st.session_state:
    st.warning("Сначала войди в аккаунт на странице «Вход и регистрация».")
    st.stop()

pseudonym = st.session_state["pseudonym"]

lab_num = st.selectbox("Номер работы:", [1, 2, 3, 4, 5], format_func=lambda n: f"Лабораторная №{n}")
anon_confirm = st.checkbox("Я удалил(а) из файла титульный лист и ФИО")
uploaded_file = st.file_uploader("Отчёт в формате PDF", type=["pdf"])

if uploaded_file:
    size_mb = uploaded_file.size / (1024 * 1024)
    st.caption(f"Файл: {uploaded_file.name}, {size_mb:.1f} МБ")

if st.button("Отправить на проверку", type="primary"):
    errors = []

    if not anon_confirm:
        errors.append("Подтвердите, что удалили из файла титульный лист и ФИО.")

    if uploaded_file is None:
        errors.append("Прикрепите отчёт в формате PDF.")
    elif uploaded_file.size > 15 * 1024 * 1024:
        errors.append("Файл слишком большой. Максимальный размер — 15 МБ.")

    if errors:
        for error in errors:
            st.warning(error)
    else:
        file_path = save_uploaded_pdf(uploaded_file.getvalue(), uploaded_file.name)
        add_submission(pseudonym, lab_num, file_path)
        st.success("Работа отправлена на проверку! Пока её проверяют, проверь чужую работу.")
