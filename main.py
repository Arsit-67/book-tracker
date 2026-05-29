import json
import os
from datetime import datetime

DATA_FILE = "books.json"

def load_books():
    """Загружает книги из JSON-файла."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_books(books):
    """Сохраняет книги в JSON-файл."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=2)

def add_book(books):
    """Добавляет новую книгу."""
    print("\n--- Добавление книги ---")
    author = input("Автор: ").strip()
    title = input("Название: ").strip()
    
    # Проверка на дубликат (автор + название)
    for book in books:
        if book["author"].lower() == author.lower() and book["title"].lower() == title.lower():
            print("❌ Такая книга уже есть в списке!")
            return
    
    try:
        rating = int(input("Оценка (1–5): "))
        if rating < 1 or rating > 5:
            print("❌ Оценка должна быть от 1 до 5")
            return
    except ValueError:
        print("❌ Введите целое число")
        return
    
    date = input("Дата прочтения (ГГГГ-ММ-ДД): ").strip()
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    books.append({
        "author": author,
        "title": title,
        "rating": rating,
        "date": date
    })
    save_books(books)
    print("✅ Книга добавлена!")

def show_books(books):
    """Показывает все книги."""
    print("\n--- Список книг ---")
    if not books:
        print("Нет добавленных книг.")
        return
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['author']} — {book['title']} | Оценка: {book['rating']} | Дата: {book['date']}")

def show_avg_rating(books):
    """Показывает среднюю оценку."""
    if not books:
        print("Нет книг для расчёта.")
        return
    avg = sum(b["rating"] for b in books) / len(books)
    print(f"\nСредняя оценка: {avg:.2f}")

def show_author_stats(books):
    """Статистика по авторам."""
    if not books:
        print("Нет книг для статистики.")
        return
    stats = {}
    for book in books:
        author = book["author"]
        stats[author] = stats.get(author, 0) + 1
    print("\n--- Статистика по авторам ---")
    for author, count in stats.items():
        print(f"{author}: {count} книг(и)")

def delete_book(books):
    """Удаляет книгу по индексу."""
    if not books:
        print("Нет книг для удаления.")
        return
    show_books(books)
    try:
        idx = int(input("\nВведите номер книги для удаления: ")) - 1
        if 0 <= idx < len(books):
            removed = books.pop(idx)
            save_books(books)
            print(f"✅ Удалена: {removed['author']} — {removed['title']}")
        else:
            print("❌ Неверный номер")
    except ValueError:
        print("❌ Введите число")

def main():
    books = load_books()
    while True:
        print("\n" + "=" * 40)
        print("📚 Трекер прочитанных книг")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Показать среднюю оценку")
        print("4. Статистика по авторам")
        print("5. Удалить книгу")
        print("6. Выход")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == "1":
            add_book(books)
        elif choice == "2":
            show_books(books)
        elif choice == "3":
            show_avg_rating(books)
        elif choice == "4":
            show_author_stats(books)
        elif choice == "5":
            delete_book(books)
        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("❌ Неверный ввод")

if __name__ == "__main__":
    main()