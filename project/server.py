from http.server import HTTPServer, BaseHTTPRequestHandler


class ContactsOnlyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # На любой GET-запрос возвращаем страницу контактов
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        try:
            with open("contacts.html", "rb") as f:
                content = f.read()
            self.wfile.write(content)
        except FileNotFoundError:
            # Отправляем сообщение об ошибке (без байтового литерала с кириллицей)
            error_message = "<h1>Файл contacts.html не найден</h1>"
            self.wfile.write(error_message.encode("utf-8"))


if __name__ == "__main__":
    server_address = ("", 8000)  # Порт 8000
    httpd = HTTPServer(server_address, ContactsOnlyHandler)
    print("Сервер запущен на http://localhost:8000")
    print("На любой GET-запрос будет отдаваться страница 'Контакты'")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
        httpd.server_close()
