from flask import Flask, request
import socket

app = Flask(__name__)

# หน้าเว็บฟอร์ม
form_html = """
<!doctype html>
<title>Send Message</title>
<h1>Send a message to the socket server</h1>
<form method="post">
  <textarea name="message"></textarea><br>
  <input type="submit" value="Send">
</form>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        message = request.form['message']

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
                client_socket.connect(('socket_server', 12345))
                client_socket.sendall(message.encode())
                response = client_socket.recv(1024).decode()

            return f"<h1>Message sent:</h1><p>{message}</p><h2>Response from server:</h2><p>{response}</p>"
        except Exception as e:
            return f"<h1>Error connecting to socket server:</h1><p>{e}</p>", 500

    return form_html

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)