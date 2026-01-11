# simple_api.py - АБСОЛЮТНО МИНИМАЛЬНЫЙ API
import json
from http.server import HTTPServer, BaseHTTPRequestHandler

# Простые данные в памяти
books = [
    {"id": 1, "title": "Книга 1", "author": "Автор 1"},
    {"id": 2, "title": "Книга 2", "author": "Автор 2"}
]

class APIHandler(BaseHTTPRequestHandler):
    
    def do_GET(self):
        if self.path == '/api/books':
            self.send_json(200, {"books": books})
        elif self.path == '/health':
            self.send_json(200, {"status": "ok"})
        elif self.path == '/':
            self.send_json(200, {"message": "API работает"})
        else:
            self.send_json(404, {"error": "Не найдено"})
    
    def do_POST(self):
        if self.path == '/api/books':
            content_length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(content_length))
            
            new_book = {
                "id": max([b["id"] for b in books]) + 1 if books else 1,
                "title": data.get("title", ""),
                "author": data.get("author", "")
            }
            books.append(new_book)
            
            self.send_json(201, {"book": new_book})
        else:
            self.send_json(404, {"error": "Не найдено"})
    
    def send_json(self, code, data):
        self.send_response(code)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode())

print("="*50)
print("🎯 СУПЕР-ПРОСТОЙ API СЕРВЕР")
print("="*50)
print("📌 Запущен на порту 9999")
print("🔗 Endpoints:")
print("   GET  http://localhost:9999/api/books")
print("   POST http://localhost:9999/api/books")
print("   GET  http://localhost:9999/health")
print("="*50)
print("✅ НЕТ HTML - ТОЛЬКО JSON!")
print("="*50)

# Запускаем на порту 9999
server = HTTPServer(('', 9999), APIHandler)
server.serve_forever()