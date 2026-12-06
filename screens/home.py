import streamlit as st

# Глобальные CSS-стили в фирменном стиле Томского политехнического университета (ТПУ)
st.markdown("""
    <style>
    /* Шрифт и основной фон */
    html, body, [class*="css"] {
        font-family: 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif;
    }

    /* Шапка в стиле портала ТПУ */
    .tpu-header {
        background: linear-gradient(120deg, #00662B 0%, #00853E 65%, #00A14B 100%);
        padding: 1.8rem 2.2rem;
        border-radius: 12px;
        color: #FFFFFF;
        margin-bottom: 1.8rem;
        box-shadow: 0 6px 20px rgba(0, 122, 51, 0.18);
        display: flex;
        align-items: center;
        gap: 1.5rem;
        border-bottom: 4px solid #004D20;
    }
    .tpu-logo-box {
        background: #FFFFFF;
        padding: 10px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        min-width: 74px;
        height: 74px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.12);
    }
    .tpu-header-text h1 {
        color: #FFFFFF !important;
        margin: 0 0 0.35rem 0;
        font-size: 1.75rem;
        font-weight: 700;
        letter-spacing: 0.2px;
    }
    .tpu-header-text .tpu-subtitle {
        color: #DDF3E6;
        margin: 0;
        font-size: 0.98rem;
        line-height: 1.45;
    }
    .tpu-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.18);
        color: #FFFFFF;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        padding: 3px 10px;
        border-radius: 4px;
        margin-bottom: 0.5rem;
    }

    /* Заголовки секций с фирменной зелёной чертой ТПУ */
    .tpu-section-title {
        color: #1D252C;
        font-size: 1.3rem;
        font-weight: 700;
        margin: 1.5rem 0 1rem 0;
        padding-left: 12px;
        border-left: 4px solid #007A33;
    }

    /* Карточки шагов */
    .tpu-step-card {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #007A33;
        border-radius: 8px;
        padding: 0.95rem 1.2rem;
        margin-bottom: 0.75rem;
        transition: transform 0.15s ease;
    }
    .tpu-step-num {
        color: #007A33;
        font-weight: 700;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .tpu-step-title {
        color: #1D252C;
        font-weight: 700;
        font-size: 1.05rem;
        margin: 2px 0 4px 0;
    }
    .tpu-step-desc {
        color: #475569;
        font-size: 0.94rem;
        margin: 0;
    }

    /* Сетка критериев */
    .tpu-crit-item {
        background: #FFFFFF;
        border: 1px solid #DCE7E0;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.55rem;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    .tpu-crit-num {
        background: #007A33;
        color: white;
        font-weight: 700;
        width: 26px;
        height: 26px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 0.85rem;
        flex-shrink: 0;
    }
    .tpu-crit-text {
        color: #1D252C;
        font-size: 0.95rem;
    }

    /* Кнопка в стиле ТПУ */
    div.stButton > button[kind="primary"] {
        background-color: #007A33 !important;
        border-color: #007A33 !important;
        color: white !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        padding: 0.6rem 1.4rem !important;
        box-shadow: 0 3px 10px rgba(0, 122, 51, 0.22) !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #005E27 !important;
        border-color: #005E27 !important;
    }
    </style>

    <!-- Шапка с SVG-эмблемой ТПУ -->
    <div class="tpu-header">
        <div class="tpu-logo-box">
            <svg width="54" height="54" viewBox="0 0 100 100" xmlns="http://w3.org">
                <path d="M15 10 H85 V55 C85 78 50 93 50 93 C50 93 15 78 15 55 Z" fill="#007A33"/>
                <path d="M21 16 H79 V54 C79 73 50 86 50 86 C50 86 21 73 21 54 Z" fill="none" stroke="#FFFFFF" stroke-width="2.5"/>
                <text x="50" y="54" font-family="Arial, sans-serif" font-weight="900" font-size="25" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">ТПУ</text>
                <text x="50" y="70" font-family="Arial, sans-serif" font-weight="700" font-size="10" fill="#B8E6C8" text-anchor="middle" letter-spacing="1.5">1896</text>
            </svg>
        </div>
        <div class="tpu-header-text">
            <div class="tpu-badge">Томский политехнический университет</div>
            <h1>PeerCheck ТПУ — взаимная проверка работ</h1>
            <p class="tpu-subtitle">Образовательный сервис анонимного рецензирования лабораторных работ и обмена конструктивной обратной связью между студентами.</p>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown('<div class="tpu-section-title">Как это работает</div>', unsafe_allow_html=True)

st.markdown("""
<div class="tpu-step-card">
    <div class="tpu-step-num">Шаг 01</div>
    <div class="tpu-step-title">Зарегистрируйся по учебной почте</div>
    <p class="tpu-step-desc">Укажи свой email и придумай пароль. Система автоматически выдаст тебе случайный псевдоним, который будут видеть другие студенты.</p>
</div>
<div class="tpu-step-card">
    <div class="tpu-step-num">Шаг 02</div>
    <div class="tpu-step-title">Сдай лабораторную работу в PDF</div>
    <p class="tpu-step-desc">Загрузи отчёт в формате PDF (до 15 МБ). Перед отправкой обязательно удали из файла титульный лист, ФИО и номер группы.</p>
</div>
<div class="tpu-step-card">
    <div class="tpu-step-num">Шаг 03</div>
    <div class="tpu-step-title">Проверь чужую работу</div>
    <p class="tpu-step-desc">Система выдаст случайную анонимную работу однокурсника. Оцени её по 5 критериям и напиши развёрнутый комментарий (от 50 символов).</p>
</div>
<div class="tpu-step-card">
    <div class="tpu-step-num">Шаг 04</div>
    <div class="tpu-step-title">Посмотри отзывы на свою работу</div>
    <p class="tpu-step-desc">Изучи оценки и советы рецензентов. Раздел откроется автоматически, как только ты проверишь не меньше чужих работ, чем сдал сам.</p>
</div>
""", unsafe_allow_html=True)


st.markdown('<div class="tpu-section-title">По каким критериям оцениваем</div>', unsafe_allow_html=True)

st.markdown("""
<div class="tpu-crit-item">
    <span class="tpu-crit-num">1</span>
    <span class="tpu-crit-text"><strong>Полнота выполнения задания</strong> — код решает поставленную задачу</span>
</div>
<div class="tpu-crit-item">
    <span class="tpu-crit-num">2</span>
    <span class="tpu-crit-text"><strong>Читаемость и структура кода</strong> — понятные имена переменных, аккуратные отступы</span>
</div>
<div class="tpu-crit-item">
    <span class="tpu-crit-num">3</span>
    <span class="tpu-crit-text"><strong>Наличие скриншотов</strong> — подтверждение работы программы и пройденных тестов</span>
</div>
<div class="tpu-crit-item">
    <span class="tpu-crit-num">4</span>
    <span class="tpu-crit-text"><strong>Качество оформления отчёта</strong> — наличие цели, хода работы и логичной структуры</span>
</div>
<div class="tpu-crit-item">
    <span class="tpu-crit-num">5</span>
    <span class="tpu-crit-text"><strong>Наличие и осмысленность выводов</strong> — аргументированные итоги по результатам работы</span>
</div>
""", unsafe_allow_html=True)

st.write("")
st.info("**Полная анонимность:** твою электронную почту не видят ни авторы, ни проверяющие — в системе используется только сгенерированный псевдоним.")

st.write("")
if st.button("Перейти к загрузке лабораторной", type="primary"):
    st.switch_page("screens/submit.py")

