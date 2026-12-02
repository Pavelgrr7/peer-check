import streamlit as st

submitted, reviewed = get_student_counts(pseudonym)
st.write(f"Сдано своих работ: **{submitted}**, проверено чужих: **{reviewed}**")

if not can_view_own_reviews(submitted, reviewed):
    if submitted == 0:
        st.info("Ты ещё не сдал ни одной работы.")
    else:
        remaining = submitted - reviewed
        st.warning(
            f"Отзывы откроются, когда проверишь чужих работ не меньше, чем сдал своих. "
            f"Осталось проверить: **{remaining}**."
        )
    st.stop()

reviews = get_reviews_for_student(pseudonym)
if not reviews:
    st.info("Твои работы ещё не проверили, загляни позже.")
    st.stop()

for review in reviews:
    ratings = [
        review["c1_score"],
        review["c2_score"],
        review["c3_score"],
        review["c4_score"],
        review["c5_score"]
    ]
    with st.container(border=True):
        st.subheader(f"Лабораторная №{review['lab_number']}")
        avg_score = calculate_final_score(ratings)
        st.metric("Средний балл", f"{avg_score} из 5")
        st.write(f"**Оценки по критериям:** {', '.join(map(str, ratings))}")
        st.write(f"**Комментарий:** {review['comment']}")
        st.caption(f"Рецензент: {review['reviewer_token']}")
