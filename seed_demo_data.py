"""
Создаёт демо-пользователей, их работы и рецензии.
Запуск: python seed_demo_data.py
"""
from pathlib import Path
from database import (add_review, add_submission, add_user, get_user_by_email,
                      init_db, pseudonym_exists)
from roulette import generate_pseudonym, hash_password

UPLOADS_DIR = Path("uploads")


def create_minimal_pdf(file_path: Path, title: str, text: str) -> None:
    """Создаёт простой одностраничный PDF без сторонних библиотек (только латиница)."""
    content = f"BT /F1 16 Tf 50 720 Td ({title}) Tj 0 -30 Td /F1 11 Tf ({text}) Tj ET"
    objects = [
        "<</Type /Catalog /Pages 2 0 R>>",
        "<</Type /Pages /Kids [3 0 R] /Count 1>>",
        "<</Type /Page /Parent 2 0 R /Resources <</Font <</F1 4 0 R>>>> "
        "/MediaBox [0 0 595 842] /Contents 5 0 R>>",
        "<</Type /Font /Subtype /Type1 /BaseFont /Helvetica>>",
        f"<</Length {len(content)}>>\nstream\n{content}\nendstream",
    ]

    # В PDF в конце файла хранится таблица (xref) с позицией каждого объекта в байтах
    pdf = "%PDF-1.4\n"
    offsets = []
    for number, body in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf += f"{number} 0 obj\n{body}\nendobj\n"

    xref_start = len(pdf)
    pdf += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n"
    for offset in offsets:
        pdf += f"{offset:010d} 00000 n \n"
    pdf += f"trailer <</Size {len(objects) + 1} /Root 1 0 R>>\nstartxref\n{xref_start}\n%%EOF\n"

    file_path.write_bytes(pdf.encode("ascii"))


DEMO_PASSWORD = "demo12345"

DEMO_USERS = [
    ("anna@demo.ru", "Lab 1 (Variant 7)", "Sorting Algorithms and Complexity"),
    ("ivan@demo.ru", "Lab 1 (Variant 4)", "Linear List Implementation in Python"),
    ("maxim@demo.ru", "Lab 1 (Variant 12)", "Parsing and SQLite Storage"),
]


def seed() -> None:
    """Создаёт 3 демо-пользователей, их работы и 2 рецензии."""
    init_db()

    if get_user_by_email(DEMO_USERS[0][0]) is not None:
        print("Демо-данные уже есть. Чтобы создать заново, удали peercheck.db и запусти снова.")
        return

    UPLOADS_DIR.mkdir(exist_ok=True)
    pseudonyms = []
    lab_ids = []
    for number, (email, title, text) in enumerate(DEMO_USERS, start=1):

        pseudonym = generate_pseudonym()
        while pseudonym_exists(pseudonym):
            pseudonym = generate_pseudonym()

        add_user(email, hash_password(DEMO_PASSWORD), pseudonym)

        file_path = UPLOADS_DIR / f"demo_lab_{number}.pdf"
        create_minimal_pdf(file_path, title, text)

        lab_ids.append(add_submission(pseudonym, 1, file_path.as_posix()))
        pseudonyms.append(pseudonym)
        pass

    add_review(
        lab_ids[2],
        pseudonyms[0],
        [5, 5, 4, 5, 5],
    "Работа выполнена качественно и аккуратно, все требования задания соблюдены, код легко читается и хорошо структурирован.",
    )

    add_review(
        lab_ids[0],
        pseudonyms[1],
        [5, 4, 5, 5, 4],
    "Отличная лабораторная работа: логика программы понятна, оформление на высоком уровне, все тесты и проверки проходят успешно.",
    )

    print(f"Пароль у всех демо-пользователей: {DEMO_PASSWORD}")
    for (email, _, _), pseudonym in zip(DEMO_USERS, pseudonyms):
        print(f"{email:15} -> {pseudonym}")

if __name__ == "__main__":
    seed()
