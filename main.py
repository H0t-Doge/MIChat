from flask import Flask, render_template
from flask_socketio import SocketIO, send

app = Flask(__name__)
app.config['SECRET_KEY'] = "extremely-safe-key" # DO NOT HARDCODE IT LIKE I JUST DID
socketio = SocketIO(app, async_mode="threading")

@socketio.on('message')

def handle_message(message):
    print(f"Received message: {message}")
    if message != "User connected!": # sends all messages received to everyone a part from 'User connected !'
        send(message, broadcast=True)


@app.route('/')
def index():
    return render_template("index.html")

if __name__ == "__main__":
    socketio.run(app, host="localhost")


    # next store messages