"""
📚 БИБЛИОТЕЧНОЕ ПРИЛОЖЕНИЕ - РАБОЧАЯ ВЕРСИЯ
"""

from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# Файл для хранения данных
DB_FILE = "books.json"

# ====================
# ФУНКЦИИ ДЛЯ РАБОТЫ С ДАННЫМИ
# ====================

def load_books():
    """Загрузить книги из файла"""
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_books(books):
    """Сохранить книги в файл"""
    try:
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(books, f, ensure_ascii=False, indent=2)
        return True
    except:
        return False

def init_database():
    """Создать начальные данные"""
    if not os.path.exists(DB_FILE):
        books = [
            {"id": 1, "title": "Мастер и Маргарита", "author": "Михаил Булгаков", "year": 1966},
            {"id": 2, "title": "Война и мир", "author": "Лев Толстой", "year": 1869},
            {"id": 3, "title": "Преступление и наказание", "author": "Федор Достоевский", "year": 1866}
        ]
        save_books(books)

# ====================
# HTML СТРАНИЦЫ
# ====================

@app.route('/')
def home():
    """Главная страница"""
    books = load_books()
    count = len(books)
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Библиотека</title>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                background-color: #f5f5f5;
            }}
            .header {{
                background: #4CAF50;
                color: white;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
            }}
            .menu {{
                background: white;
                padding: 15px;
                border-radius: 10px;
                margin: 20px 0;
            }}
            .menu a {{
                display: inline-block;
                margin: 0 10px;
                padding: 10px 20px;
                background: #2196F3;
                color: white;
                text-decoration: none;
                border-radius: 5px;
            }}
            .menu a:hover {{
                background: #1976D2;
            }}
            .stats {{
                background: #FF9800;
                color: white;
                padding: 15px;
                border-radius: 5px;
                text-align: center;
                margin: 20px 0;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Управление библиотекой</h1>
            <p>Простая система для управления книгами</p>
        </div>
        
        <div class="menu">
            <a href="/">Главная</a>
            <a href="/books">Все книги</a>
            <a href="/add">Добавить</a>
            <a href="/api">API</a>
        </div>
        
        <div class="stats">
            <h2>Статистика</h2>
            <p>Книг в библиотеке: <strong>{count}</strong></p>
        </div>
        
        <h3>Быстрые действия:</h3>
        <div style="text-align: center; margin: 30px 0;">
            <a href="/books" style="background: #4CAF50; color: white; padding: 15px 30px; 
               text-decoration: none; border-radius: 5px; display: inline-block; margin: 10px;">
               Посмотреть все книги
            </a>
            <a href="/add" style="background: #2196F3; color: white; padding: 15px 30px; 
               text-decoration: none; border-radius: 5px; display: inline-block; margin: 10px;">
               Добавить новую книгу
            </a>
        </div>
    </body>
    </html>
    '''

@app.route('/books')
def books_page():
    """Страница со всеми книгами"""
    books = load_books()
    
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Все книги</title>
        <meta charset="UTF-8">
        <style>
            body { font-family: Arial; padding: 20px; }
            .book { 
                background: white; 
                padding: 15px; 
                margin: 10px 0; 
                border-radius: 5px;
                border-left: 5px solid #4CAF50;
            }
            .actions a {
                margin-right: 10px;
                padding: 5px 10px;
                text-decoration: none;
                border-radius: 3px;
            }
            .edit { background: #FFC107; color: black; }
            .delete { background: #F44336; color: white; }
        </style>
    </head>
    <body>
        <h1>Все книги</h1>
        <a href="/">На главную</a>
        <hr>
    '''
    
    if not books:
        html += '<p>Нет книг. <a href="/add">Добавить первую</a></p>'
    else:
        for book in books:
            html += f'''
            <div class="book">
                <h3>{book.get("title", "Без названия")}</h3>
                <p>Автор: {book.get("author", "Неизвестен")}</p>
                <p>Год: {book.get("year", "Не указан")}</p>
                <p>ID: {book.get("id", "N/A")}</p>
                
                <div class="actions">
                    <a href="/edit/{book.get("id")}" class="edit">Редактировать</a>
                    <a href="/delete/{book.get("id")}" class="delete" 
                       onclick="return confirm('Удалить книгу?')">Удалить</a>
                </div>
            </div>
            '''
    
    html += '''
        <div style="margin-top: 20px;">
            <a href="/add" style="background: #2196F3; color: white; padding: 10px 20px; 
               text-decoration: none; border-radius: 5px;">
               Добавить книгу
            </a>
        </div>
    </body>
    </html>
    '''
    
    return html

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    """Добавить книгу"""
    if request.method == 'POST':
        books = load_books()
        
        # Находим максимальный ID
        max_id = max([book.get('id', 0) for book in books]) if books else 0
        
        new_book = {
            'id': max_id + 1,
            'title': request.form.get('title', '').strip(),
            'author': request.form.get('author', '').strip(),
            'year': request.form.get('year', '').strip()
        }
        
        books.append(new_book)
        save_books(books)
        
        return f'''
        <div style="text-align: center; padding: 50px;">
            <div style="background:#4CAF50;color:white;padding:30px;border-radius:10px;max-width:600px;margin:0 auto;">
                <h1>Книга добавлена!</h1>
                <h3>"{new_book['title']}"</h3>
                <p>Автор: {new_book['author']}</p>
                <p>ID: {new_book['id']}</p>
                
                <div style="margin-top:30px;">
                    <a href="/add" style="background:#2196F3;color:white;padding:10px 20px;
                       text-decoration:none;border-radius:5px;margin:0 10px;">
                       Добавить еще
                    </a>
                    <a href="/books" style="background:#9C27B0;color:white;padding:10px 20px;
                       text-decoration:none;border-radius:5px;margin:0 10px;">
                       Все книги
                    </a>
                </div>
            </div>
        </div>
        '''
    
    # Форма добавления
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Добавить книгу</title>
        <meta charset="UTF-8">
        <style>
            body { font-family: Arial; max-width: 500px; margin: 0 auto; padding: 20px; }
            .form-group { margin: 15px 0; }
            input { 
                width: 100%; 
                padding: 10px; 
                border: 1px solid #ddd; 
                border-radius: 5px; 
                box-sizing: border-box;
            }
            button { 
                background: #4CAF50; 
                color: white; 
                padding: 12px 24px; 
                border: none; 
                border-radius: 5px; 
                cursor: pointer; 
                font-size: 16px;
            }
        </style>
    </head>
    <body>
        <h1>Добавить новую книгу</h1>
        <a href="/books">Назад к списку</a>
        <hr>
        
        <form method="POST">
            <div class="form-group">
                <label>Название книги:</label>
                <input type="text" name="title" required>
            </div>
            
            <div class="form-group">
                <label>Автор:</label>
                <input type="text" name="author" required>
            </div>
            
            <div class="form-group">
                <label>Год издания:</label>
                <input type="number" name="year">
            </div>
            
            <button type="submit">Сохранить книгу</button>
            <a href="/books" style="margin-left: 20px;">Отмена</a>
        </form>
    </body>
    </html>
    '''

@app.route('/edit/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    """Редактировать книгу"""
    books = load_books()
    book_to_edit = None
    
    # Ищем книгу по ID
    for i, book in enumerate(books):
        if book.get('id') == book_id:
            book_to_edit = book
            book_index = i
            break
    
    if not book_to_edit:
        return '<h1>Книга не найдена</h1><a href="/books">Назад</a>'
    
    if request.method == 'POST':
        # Обновляем данные
        books[book_index]['title'] = request.form.get('title', book_to_edit['title'])
        books[book_index]['author'] = request.form.get('author', book_to_edit['author'])
        books[book_index]['year'] = request.form.get('year', book_to_edit['year'])
        
        save_books(books)
        
        return f'''
        <div style="text-align: center; padding: 50px;">
            <h1 style="color: green;">Книга обновлена!</h1>
            <p>"{books[book_index]['title']}"</p>
            <a href="/books">Вернуться к списку</a>
        </div>
        '''
    
    # Форма редактирования
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Редактировать книгу</title>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: Arial; max-width: 500px; margin: 0 auto; padding: 20px; }}
            .form-group {{ margin: 15px 0; }}
            input {{ 
                width: 100%; 
                padding: 10px; 
                border: 1px solid #ddd; 
                border-radius: 5px; 
                box-sizing: border-box;
            }}
            button {{ 
                background: #FFC107; 
                color: black; 
                padding: 12px 24px; 
                border: none; 
                border-radius: 5px; 
                cursor: pointer; 
                font-size: 16px;
            }}
        </style>
    </head>
    <body>
        <h1>Редактировать книгу</h1>
        <p>ID: {book_id}</p>
        <a href="/books">Назад к списку</a>
        <hr>
        
        <form method="POST">
            <div class="form-group">
                <label>Название:</label>
                <input type="text" name="title" value="{book_to_edit.get('title', '')}">
            </div>
            
            <div class="form-group">
                <label>Автор:</label>
                <input type="text" name="author" value="{book_to_edit.get('author', '')}">
            </div>
            
            <div class="form-group">
                <label>Год:</label>
                <input type="number" name="year" value="{book_to_edit.get('year', '')}">
            </div>
            
            <button type="submit">Сохранить изменения</button>
            <a href="/books" style="margin-left: 20px;">Отмена</a>
        </form>
    </body>
    </html>
    '''

@app.route('/delete/<int:book_id>', methods=['GET', 'POST'])
def delete_book(book_id):
    """Удалить книгу (DELETE)"""
    books = load_books()
    book_to_delete = None
    book_index = -1
    
    # Ищем книгу по ID
    for i, book in enumerate(books):
        if book.get('id') == book_id:
            book_to_delete = book
            book_index = i
            break
    
    if not book_to_delete:
        return '<h1>Книга не найдена</h1><a href="/books">← Назад</a>'
    
    if request.method == 'POST':
        # Удаляем книгу
        deleted_book = books.pop(book_index)
        save_books(books)
        
        return f'''
        <div style="text-align: center; padding: 50px;">
            <h1 style="color: green;"> Книга удалена!</h1>
            <p>"{deleted_book['title']}"</p>
            <a href="/books">← Вернуться к списку</a>
        </div>
        '''
    
    # Страница подтверждения
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>🗑️ Удалить книгу</title>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: Arial; text-align: center; padding: 50px; }}
            .warning {{ 
                background: #FFEBEE; 
                color: #C62828; 
                padding: 20px; 
                border-radius: 5px;
                margin: 20px 0;
            }}
            button {{ 
                padding: 10px 20px; 
                margin: 0 10px; 
                border: none; 
                border-radius: 5px; 
                cursor: pointer;
            }}
            .confirm {{ background: #F44336; color: white; }}
            .cancel {{ background: #9E9E9E; color: white; }}
        </style>
    </head>
    <body>
        <h1>🗑️ Удалить книгу</h1>
        
        <div class="warning">
            <h3>"{book_to_delete.get('title', 'Без названия')}"</h3>
            <p>Автор: {book_to_delete.get('author', 'Неизвестен')}</p>
            <p><strong>Вы уверены, что хотите удалить эту книгу?</strong></p>
            <p>Это действие нельзя отменить!</p>
        </div>
        
        <form method="POST">
            <button type="submit" class="confirm">🗑️ Да, удалить</button>
            <a href="/books" class="cancel" style="text-decoration: none;">❌ Нет, отмена</a>
        </form>
    </body>
    </html>
    '''

# ====================
# API
# ====================

@app.route('/api')
def api():
    """API: Получить все книги в формате JSON"""
    books = load_books()
    return jsonify({
        "status": "success",
        "count": len(books),
        "books": books
    })

@app.route('/api/books/<int:book_id>')
def api_get_book(book_id):
    """API: Получить книгу по ID"""
    books = load_books()
    for book in books:
        if book.get('id') == book_id:
            return jsonify(book)
    return jsonify({'error': 'Book not found'}), 404

@app.route('/health')
def health():
    """Health check для Load Balancer"""
    return jsonify({'status': 'healthy'}), 200

# ====================
# ЗАПУСК СЕРВЕРА
# ====================

# ====================
# API РОУТЫ (добавить перед запуском сервера)
# ====================

@app.route('/api', methods=['GET'])
def api_page():
    """API документация"""
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>API Documentation</title>
        <meta charset="UTF-8">
        <style>
            body { font-family: Arial; padding: 20px; max-width: 800px; margin: 0 auto; }
            .endpoint { background: #f5f5f5; padding: 15px; margin: 10px 0; border-radius: 5px; }
            code { background: #e0e0e0; padding: 2px 5px; border-radius: 3px; }
        </style>
    </head>
    <body>
        <h1>📚 API Documentation</h1>
        
        <div class="endpoint">
            <h3>📊 Health Check</h3>
            <p><code>GET /health</code></p>
            <p>Проверка работоспособности сервера</p>
            <a href="/health" target="_blank">/health</a>
        </div>
        
        <div class="endpoint">
            <h3>📖 Получить все книги</h3>
            <p><code>GET /api</code></p>
            <p>Возвращает список всех книг в формате JSON</p>
            <a href="/api" target="_blank">/api</a>
        </div>
        
        <div class="endpoint">
            <h3>🔍 Получить книгу по ID</h3>
            <p><code>GET /api/books/&lt;id&gt;</code></p>
            <p>Например: <a href="/api/books/1" target="_blank">/api/books/1</a></p>
        </div>
        
        <div style="margin-top: 30px;">
            <a href="/">← На главную</a>
        </div>
    </body>
    </html>
    '''

@app.route('/api/books', methods=['GET'])
def api_books_all():
    """API: Получить все книги (альтернативный endpoint)"""
    books = load_books()
    return jsonify({
        "status": "success",
        "count": len(books),
        "books": books
    })

if __name__ == '__main__':
    # Создаем базу данных
    init_database()
    
    print("=" * 50)
    print(" БИБЛИОТЕЧНОЕ ПРИЛОЖЕНИЕ ЗАПУЩЕНО")
    print("=" * 50)
    print(" Главная страница: http://localhost:5000")
    print(" Все книги:        http://localhost:5000/books")
    print(" Добавить книгу:   http://localhost:5000/add")
    print(" API (JSON):       http://localhost:5000/api")
    print(" Health check:     http://localhost:5000/health")
    print("=" * 50)
   

    
    app.run(host='0.0.0.0', port=5000, debug=True)