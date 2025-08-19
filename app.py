from flask import Flask, render_template
from flask_socketio import SocketIO, emit

# inicializa o app Flask
app = Flask(__name__)

# inicializa o SocketIO
socketio = SocketIO(app)

# rota para renderizar o index.html
@app.route('/')
def index():
    return render_template('index.html')

# evento que escuta mensagens enviadas
@socketio.on('message')
def handle_message(msg):
    emit('message', msg, broadcast=True)

# executa o programa
if __name__ == '__main__':
    socketio.run(app, debug=True)