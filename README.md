# Каталог книг

Вебзастосунок для лабораторних робіт №6–7. Список книг зберігається в локальній базі SQLite. Книги можна додавати, переглядати, редагувати та видаляти.

## Запуск у Windows

```cmd
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

Відкрий <http://127.0.0.1:5000/>. Файл `data.db` і таблиця `books` створяться автоматично. Комбінація Ctrl+C зупиняє сервер.
