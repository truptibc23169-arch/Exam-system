from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "secret"

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question = db.Column(db.Text)
    option1 = db.Column(db.String(200))
    option2 = db.Column(db.String(200))
    option3 = db.Column(db.String(200))
    option4 = db.Column(db.String(200))
    answer = db.Column(db.String(200))

class Score(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    user_name = db.Column(db.String(100))
    user_email = db.Column(db.String(100))
    score = db.Column(db.Integer)
    total_questions = db.Column(db.Integer)
    exam_date = db.Column(db.DateTime, default=datetime.utcnow)


# HOME PAGE
@app.route('/')
def home():
    return render_template("login.html")


# REGISTER
@app.route('/register', methods=['GET','POST'])
def register():
    error_message = ""
    if request.method == 'POST':
        name = request.form['name'].strip()
        email = request.form['email'].strip()
        password = request.form['password'].strip()

        # Check if email already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return render_template("register.html", error="Email already registered")

        # Insert new user
        new_user = User(name=name, email=email, password=password)
        db.session.add(new_user)
        db.session.commit()

        return render_template("register.html", success="Registration successful! Please login.")

    return render_template("register.html")


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template("login.html")
    
    email = request.form['email'].strip()
    password = request.form['password'].strip()

    user = User.query.filter_by(email=email).first()

    if user and user.password == password:
        session['user'] = user.email
        session['user_name'] = user.name
        return redirect('/dashboard')

    return render_template("login.html", error="Invalid email or password")


# DASHBOARD
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    return render_template("dashboard.html", user_name=session.get('user_name'))


# EXAM PAGE
@app.route('/exam')
def exam():
    if 'user' not in session:
        return redirect('/')
    try:
        questions = Question.query.all()
        return render_template("exam.html", questions=questions, user_name=session.get('user_name'))
    except Exception as e:
        print(f"Error in exam route: {e}")
        return "Error loading exam", 500


# SUBMIT
@app.route('/submit', methods=['POST'])
def submit():
    if 'user' not in session:
        return redirect('/')
    
    try:
        score = 0
        questions = Question.query.all()
        total_questions = len(questions)

        for q in questions:
            qid = str(q.id)
            correct = q.answer
            user_ans = request.form.get(qid)

            if user_ans == correct:
                score += 1

        # Save score to database
        user_email = session.get('user')
        user = User.query.filter_by(email=user_email).first()
        
        if user:
            new_score = Score(user_id=user.id, user_name=user.name, user_email=user_email, score=score, total_questions=total_questions)
            db.session.add(new_score)
            db.session.commit()

        return render_template("result.html", score=score, total=total_questions, user_name=session.get('user_name'))
    except Exception as e:
        print(f"Error in submit route: {e}")
        return "Error submitting exam", 500


# ALL MARKS DASHBOARD
@app.route('/marks')
def marks():
    if 'user' not in session:
        return redirect('/')
    try:
        all_scores = Score.query.order_by(Score.exam_date.desc()).all()
        return render_template("marks.html", scores=all_scores, user_name=session.get('user_name'))
    except Exception as e:
        print(f"Error in marks route: {e}")
        return render_template("marks.html", scores=[])


# LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)