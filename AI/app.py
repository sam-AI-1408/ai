from flask import Flask, render_template, request, redirect, url_for, session
from backend import auth, task_tracker, academic_tracker, quest_system, leveling as leveling_system
from flask_sqlalchemy import SQLAlchemy
from init_db import init_db
from datetime import datetime


app = Flask(__name__)
init_db()

# Add after app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sam_ai.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)

class AcademicLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    hours = db.Column(db.Float, nullable=False)

app.secret_key = 'your-secret-key'  # Use a strong random string in production

# Home/Login Page
@app.route('/')
def home():
    return render_template('login.html')


# Register Route
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        success = auth.register_user(username, password)
        if success:
            return redirect(url_for('login'))
        else:
            return "Username already exists"
    return render_template('register.html')


# Login Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if auth.login_user(username, password):
            session['username'] = username  # ✅ Store in session
            return redirect(url_for('dashboard'))
        else:
            return "Invalid credentials"
    return render_template('login.html')


# Dashboard Route
@app.route('/dashboard')
def dashboard():
    username = session.get('username')
    if not username:
        return redirect(url_for('login'))

    tasks = task_tracker.get_tasks(username)
    level = leveling_system.get_level(username)
    xp = leveling_system.get_xp(username)
    quests = quest_system.load_quests(username)
    study_sessions = academic_tracker.get_study_sessions(username)  # List of tuples

    # ✅ Convert list of tuples to dict: {subject: total_hours}
    academics = {}
    for subject, hours, date in study_sessions:
        if subject in academics:
            academics[subject] += hours
        else:
            academics[subject] = hours

    return render_template('dashboard.html',
                           username=username,
                           tasks=tasks,
                           level=level,
                           xp=xp,
                           quests=quests,
                           academics=academics)  # ✅ Pass this to the template


# Add Task Route
@app.route('/add_task', methods=['POST'])
def add_task_route():
    username = session.get('username')
    if not username:
        return redirect('/login')

    title = request.form['title']
    description = request.form['description']

    task_tracker.add_task(username, title, description)
    leveling_system.add_xp(username, 10)  # 🎮 Add XP for gamification

    return redirect('/dashboard')

@app.route('/add_academic', methods=['POST'])
def add_academic():
    username = session.get('username')
    if not username:
        return redirect('/login')

    subject = request.form['subject']
    hours = request.form['hours']

    academic_tracker.log_study_session(username, subject, hours)
    leveling_system.add_xp(username, int(float(hours)) * 5)  # 5 XP per hour

    return redirect('/dashboard')

@app.route('/add_task', methods=['POST'])
def add_task():
    username = session.get('username')
    title = request.form['title']
    description = request.form['description']

    new_task = Task(username=username, title=title, description=description)
    db.session.add(new_task)
    db.session.commit()

    return redirect('/dashboard')

@app.route('/log_academics', methods=['POST'])
def log_academics():
    username = session.get('username')
    subject = request.form['subject']
    hours = int(request.form['hours'])

    academic_tracker.log_study_session(username, subject, hours)
    leveling_system.add_xp(username, hours * 5)  # Award XP

    return redirect('/dashboard')





# Logout Route (optional but recommended)
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect('/login')


if __name__ == '__main__':
    app.run(debug=True)
