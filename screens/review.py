import streamlit as st
from database import add_review, get_unreviewed_submissions
from roulette import validate_review

CRITERIA = [
    "1. Полнота выполнения задания (код решает задачу)",
    "2. Читаемость и структура кода (понятные имена, отступы)",
    "3. Наличие скриншотов работы программы и тестов",
    "4. Качество оформления отчёта (цель, ход работы)",
    "5. Наличие и осмысленность выводов",
]

st.title("🔍 Проверить чужую работу")

if "pseudonym" not in st.session_state:
    st.info("Сначала войди на странице «Вход и регистрация».")
    st.stop()

pseudonym = st.session_state["pseudonym"]

# Шаг схемы: «Список лабораторных работ, открытых к проверке»
all_submissions = get_unreviewed_submissions()
available_labs = [sub for sub in all_submissions if sub["student_token"] != pseudonym]

if not available_labs:
    st.info("Сейчас нет доступных чужих работ для проверки. Загляни позже!")
    if st.button("🏠 Перейти на главную"):
        st.switch_page("screens/home.py")
    st.stop()

# Шаг схемы: «Выбрать лабу для проверки»
selected_lab = st.selectbox(
    "Выберите лабораторную работу из списка открытых к проверке:",
    options=available_labs,
    format_func=lambda sub: f"Работа #{sub['id']} — Лабораторная №{sub['lab_number']} (автор: {sub['student_token']})"
)

st.divider()

# Шаг схемы: «Содержимое лабы, список критериев оценки»
col_pdf, col_form = st.columns([1.2, 1], gap="large")

with col_pdf:
    st.subheader("📄 Содержимое лабораторной")
    st.caption(f"Файл: {selected_lab['file_path']}")
    try:
        st.pdf(selected_lab["file_path"])
    except Exception:
        with open(selected_lab["file_path"], "rb") as f:
            st.download_button(
                "📥 Скачать PDF-отчёт для просмотра",
                data=f.read(),
                file_name=f"lab_{selected_lab['lab_number']}.pdf",
                mime="application/pdf"
            )

with col_form:
    st.subheader("📝 Критерии оценки")
    scores = []
    for crit in CRITERIA:
        val = st.slider(crit, min_value=1, max_value=5, value=3, key=f"crit_{selected_lab['id']}_{crit}")
        scores.append(val)

    comment = st.text_area(
        "Комментарий к работе (минимум 50 символов):",
        key=f"comment_{selected_lab['id']}",
        placeholder="Опишите сильные стороны работы и что можно улучшить..."
    )

    # Шаг схемы: «Выставлены ли критерии? -> Да / Нет»
    if st.button("Отправить оценку", type="primary"):
        is_valid, err_msg = validate_review(scores, comment)
        if not is_valid:
            st.warning(err_msg)
        else:
            add_review(selected_lab["id"], pseudonym, scores, comment.strip())
            st.success("✅ Оценка успешно опубликована! Спасибо за проверку.")
            if st.button("🏠 Перейти на главную"):
                st.switch_page("screens/home.py")

