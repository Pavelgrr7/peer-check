import streamlit as st
from database import add_user, get_user_by_email, pseudonym_exists
from roulette import check_password, generate_pseudonym, hash_password, validate_registration

st.title("Вход и регистрация")

if "pseudonym" in st.session_state:
    st.success(f"Ты вошёл как **{st.session_state['pseudonym']}**. Другие пользователи видят только этот псевдоним.")
    st.stop()

tab_login, tab_register = st.tabs(["Вход", "Регистрация"])

with tab_login:
    email = st.text_input("Почта", key="login_email")
    password = st.text_input("Пароль", type="password", key="login_password")
    if st.button("Войти", type="primary"):
        user = get_user_by_email(email)
        if user is None or not check_password(password, user["password_hash"]):
            st.warning("Неверная почта или пароль")
        else:
            st.session_state["pseudonym"] = user["pseudonym"]
            st.rerun()

with tab_register:
    new_email = st.text_input("Почта", key="register_email")
    new_password = st.text_input("Пароль (от 8 символов)", type="password", key="register_password")
    repeat_password = st.text_input("Повтори пароль", type="password", key="register_repeat")
    if st.button("Зарегистрироваться", type="primary"):
        is_valid, error_msg = validate_registration(new_email, new_password)
        if not is_valid:
            st.warning(error_msg)
        elif new_password != repeat_password:
            st.warning("Пароли не совпадают")
        elif get_user_by_email(new_email) is not None:
            st.warning("Эта почта уже зарегистрирована, войди на вкладке «Вход»")
        else:
            pseudonym = generate_pseudonym()
            while pseudonym_exists(pseudonym):
                pseudonym = generate_pseudonym()
            add_user(new_email, hash_password(new_password), pseudonym)
            st.session_state["pseudonym"] = pseudonym
            st.rerun()
            

            

