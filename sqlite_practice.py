import argparse
import sqlite3
from contextlib import closing
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Изменить записи ЛР 3 напрямую через SQLite")
    parser.add_argument("--db", type=Path, default=Path(__file__).with_name("pis.sqlite3"))
    parser.add_argument("--author", required=True, help="имя пользователя из админки")
    args = parser.parse_args()
    if not args.db.is_file():
        parser.error("Сначала примените миграции и создайте данные через админку.")
    with closing(sqlite3.connect(args.db)) as db, db:
        db.execute("PRAGMA foreign_keys=ON")
        row = db.execute("SELECT id FROM auth_user WHERE username = ?", (args.author,)).fetchone()
        if row is None:
            parser.error("Пользователь не найден.")
        updated = db.execute("UPDATE articles_article SET text = ? WHERE title = ?",
            ("Маршрут обновлён: тропа идёт вдоль реки до деревянного моста.", "Тропа у реки")).rowcount
        renamed = db.execute("UPDATE articles_article SET title = ? WHERE title = ?",
            ("Заметки у старой станции", "Старая станция")).rowcount
        db.execute(
            "INSERT INTO articles_article (title, text, author_id, created_date) "
            "VALUES (?, ?, ?, date('now','localtime')) ON CONFLICT(title) DO NOTHING",
            ("Карта вечернего маршрута", "Добавил четвёртую запись через sqlite3.", row[0]),
        )
        print(f"Изменено текстов: {updated}. Переименовано статей: {renamed}.")
        for article_id, title, text in db.execute("SELECT id,title,text FROM articles_article ORDER BY id"):
            print(f"{article_id}: {title} — {text}")

if __name__ == "__main__":
    main()
