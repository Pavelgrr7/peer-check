import streamlit as st

st.markdown("""
    <style>
    .tpu-help-card {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #007A33;
        border-radius: 8px;
        padding: 1.2rem 1.4rem;
        margin-bottom: 1.2rem;
    }
    .tpu-help-card h4 {
        color: #007A33;
        margin: 0 0 0.5rem 0;
    }
    .tpu-help-card p {
        margin: 0.3rem 0;
        color: #1D252C;
        font-size: 0.96rem;
    }
    .tpu-help-card a {
        color: #007A33;
        font-weight: 600;
        text-decoration: none;
    }
    .tpu-help-card a:hover {
        text-decoration: underline;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🆘 Помощь и контакты")
st.write("Возникли трудности с загрузкой работы, проверкой или доступом к отзывам? Свяжитесь с командой поддержки или изучите ответы на частые вопросы.")

st.subheader("📞 Связаться с нами")
st.markdown("""
<div class="tpu-help-card">
    <h4>Техническая поддержка PeerCheck ТПУ</h4>
    <p>📧 Электронная почта: <a href="mailto:peercheck-support@tpu.ru">peercheck-support@tpu.ru</a></p>
    <p>💬 Telegram-чат поддержки: <a href="https://t.me" target="_blank">@tpu_peercheck_help</a></p>
    <p>🌐 Официальный портал ТПУ: <a href="https://tpu.ru" target="_blank">tpu.ru</a></p>
    <p style="color:#64748B; font-size:0.85rem; margin-top:0.7rem;">График работы поддержки: пн–пт с 09:00 до 18:00 (Томск)</p>
</div>
""", unsafe_allow_html=True)

st.subheader("❓ Частые вопросы (FAQ)")
with st.expander("Почему закрыт раздел «Мои отзывы»?", expanded=True):
    st.write("Доступ к рецензиям на вашу работу открывается автоматически, как только количество проверенных вами чужих работ станет не меньше, чем сданных своих.")

with st.expander("Видят ли однокурсники мою почту или фамилию?"):
    st.write("Нет. В системе используется только случайно сгенерированный псевдоним. Обязательно удаляйте титульный лист и ФИО из PDF-файла перед отправкой.")

with st.expander("Какой формат и размер файла поддерживается?"):
    st.write("Принимаются только отчёты в формате PDF размером не более 15 МБ.")
