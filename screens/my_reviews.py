import streamlit as st
from database import get_reviews_for_student, get_student_counts
from roulette import calculate_final_score, can_view_own_reviews

st.title("👤 Мой личный кабинет")

if "pseudonym" not in st.session_state:
    st.info("Сначала войди на странице «Вход и регистрация».")
    st.stop()

pseudonym = st.session_state["pseudonym"]
submitted, reviewed = get_student_counts(pseudonym)

# Блок 1: Информация об аккаунте (как на схеме)
with st.container(border=True):
    st.subheader("📋 Информация об аккаунте")
    col1, col2, col3 = st.columns(3)
    col1.metric("Ваш псевдоним", pseudonym)
    col2.metric("Сдано работ", submitted)
    col3.metric("Проверено чужих", reviewed)

st.divider()

# Блок 2: Проверка статуса и архив оценённых работ
st.subheader("🗂 Архив работ и оценки")

if not can_view_own_reviews(submitted, reviewed):
    if submitted == 0:
        st.info("Ты ещё не сдал ни одной лабораторной работы. Загрузи первую работу в разделе «Сдать лабораторную».")
    else:
        remaining = submitted - reviewed
        st.warning(
            f"Доступ к оценкам закрыт: по правилам взаимной проверки нужно проверить чужих работ не меньше, чем сдал своих. "
            f"Осталось проверить: **{remaining}**."
        )
    if st.button("🏠 Перейти на главную"):
        st.switch_page("screens/home.py")
    st.stop()

reviews = get_reviews_for_student(pseudonym)

# Ветка схемы: «Выставлена ли оценка? -> Нет / Да»
if not reviews:
    st.info("⏳ Оценка ещё не выставлена: твои работы находятся на проверке у других студентов. Загляни позже!")
else:
    st.success(f"Готово! По вашим работам выставлено оценок: {len(reviews)}")
    for review in reviews:
        ratings = [
            review["c1_score"],
            review["c2_score"],
            review["c3_score"],
            review["c4_score"],
            review["c5_score"]
        ]
        with st.container(border=True):
            st.subheader(f"Лабораторная работа №{review['lab_number']}")
            avg_score = calculate_final_score(ratings)
            st.metric("Итоговая оценка", f"{avg_score} из 5")
            st.write(f"**Баллы по 5 критериям:** {', '.join(map(str, ratings))}")
            st.write(f"**Комментарий проверяющего:** {review['comment']}")
            st.caption(f"Рецензент: {review['reviewer_token']}")

st.write("")
# Ветка схемы: «Перейти на главную»
if st.button("🏠 Перейти на главную", type="primary"):
    st.switch_page("screens/home.py")
