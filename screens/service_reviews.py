import streamlit as st

st.title("⭐ Отзывы о сервисе")
st.write("Поделитесь впечатлениями о работе платформы взаимной проверки работ ТПУ или предложите идеи по её улучшению.")

if "service_reviews" not in st.session_state:
    st.session_state["service_reviews"] = [
        {
            "author": "Сибирский Кедр #402",
            "rating": 5,
            "text": "Удобный интерфейс в стиле ТПУ, сразу понятно, сколько работ осталось проверить!"
        },
        {
            "author": "Томский Лис #118",
            "rating": 5,
            "text": "Быстрая анонимная проверка, помогло найти ошибки в оформлении отчёта до сдачи преподавателю."
        }
    ]

with st.form("service_feedback_form"):
    rating = st.slider("Оцените удобство платформы:", 1, 5, 5)
    feedback_text = st.text_area(
        "Ваш отзыв или предложение:",
        placeholder="Напишите пару слов о работе сервиса..."
    )
    submitted = st.form_submit_button("Опубликовать отзыв", type="primary")

    if submitted:
        if len(feedback_text.strip()) < 5:
            st.warning("Пожалуйста, напишите хотя бы несколько слов.")
        else:
            author_name = st.session_state.get("pseudonym", "Студент ТПУ")
            st.session_state["service_reviews"].insert(0, {
                "author": author_name,
                "rating": rating,
                "text": feedback_text.strip()
            })
            st.success("Спасибо! Ваш отзыв о сервисе опубликован.")

st.divider()
st.subheader("💬 Что говорят студенты")

for item in st.session_state["service_reviews"]:
    with st.container(border=True):
        st.markdown(f"**{item['author']}** — {'⭐' * item['rating']}")
        st.write(item["text"])
