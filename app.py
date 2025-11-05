from flask import Flask, render_template, request, redirect, url_for, flash
from flask_socketio import SocketIO, emit
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user

# --- App and Extension Initialization ---
app = Flask(__name__)
app.config['SECRET_KEY'] = 'a_very_secret_key_that_should_be_changed'
socketio = SocketIO(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# --- User Model and Data ---
# In a real application, this would be a database.
users = {
    'alice': {'password': 'password1'},
    'bob': {'password': 'password2'},
    'charlie': {'password': 'password3'}
}

class User(UserMixin):
    def __init__(self, id):
        self.id = id

    @staticmethod
    def get(user_id):
        if user_id in users:
            return User(user_id)
        return None

@login_manager.user_loader
def load_user(user_id):
    return User.get(user_id)

# --- Routes ---
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('chat'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('chat'))
        
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user_data = users.get(username)
        
        if user_data and user_data['password'] == password:
            user = User(username)
            login_user(user)
            return redirect(url_for('chat'))
        else:
            flash('Invalid username or password')
            
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.')
    return redirect(url_for('login'))

@app.route('/chat')
@login_required
def chat():
    return render_template('chat.html', username=current_user.id)

# --- SocketIO Event Handlers ---
@socketio.on('connect')
def handle_connect():
    if current_user.is_authenticated:
        username = current_user.id
        emit('message', {'user': 'System', 'text': f'{username} has joined the chat.'}, broadcast=True)
    else:
        return False # Reject connection

@socketio.on('disconnect')
def handle_disconnect():
    if current_user.is_authenticated:
        username = current_user.id
        emit('message', {'user': 'System', 'text': f'{username} has left the chat.'}, broadcast=True)

@socketio.on('message')
def handle_message(data):
    if current_user.is_authenticated:
        username = current_user.id
        message_text = data.get('text', '')
        if message_text:
            emit('message', {'user': username, 'text': message_text}, broadcast=True)

# --- Main Execution ---
if __name__ == '__main__':
    socketio.run(app, debug=True)
