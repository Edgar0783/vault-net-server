import os
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from datetime import datetime

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# --- LISTA GLOBAL PARA GUARDAR EL BUZÓN PERSISTENTE ---
message_history = []

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print("[VAULT-NET] Cliente conectado")
    # Al conectarse, enviamos todo el historial guardado
    emit('load_history', message_history)

@socketio.on('send_message')
def handle_send_message(data):
    sender = data.get('sender') or data.get('user') or 'DESCONOCIDO'
    text = data.get('text') or data.get('msg') or ''
    now_time = datetime.now().strftime("%H:%M")

    payload = {
        'sender': sender,
        'user': sender,
        'text': text,
        'msg': text,
        'time': now_time
    }

    # Guardar en la lista del servidor (últimos 50 mensajes)
    message_history.append(payload)
    if len(message_history) > 50:
        message_history.pop(0)

    # Retransmitir a TODOS los clientes conectados
    emit('receive_message', payload, broadcast=True)

if __name__ == '__main__':
    # Render asigna automáticamente el puerto mediante la variable PORT
    port = int(os.environ.get('PORT', 5000))
    
    # Se agrega allow_unsafe_werkzeug=True para permitir el arranque en Render
    socketio.run(app, host='0.0.0.0', port=port, allow_unsafe_werkzeug=True)
