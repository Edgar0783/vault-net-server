# server.py - Servidor Relé Vault-Net en la Nube
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'vault_tec_secret_key_2077'
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('send_message')
def handle_message(data):
    print(f"[VAULT-NET]: Mensaje recibido de {data.get('sender')}: {data.get('text')}")
    emit('receive_message', data, broadcast=True)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    # Se añade allow_unsafe_werkzeug=True para evitar el bloqueo en Render
    socketio.run(app, host='0.0.0.0', port=port, allow_unsafe_werkzeug=True)
