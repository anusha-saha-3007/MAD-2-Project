from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    passhash = db.Column(db.String(512), nullable=False)
    is_admin = db.Column(db.Boolean, default=False, nullable=False)

    submissions = db.relationship(
        'Submission',
        backref='user',
        lazy=True,
        cascade="all, delete-orphan"
    )

    attempts = db.relationship(
        'Attempt',
        backref='user',
        lazy=True,
        cascade="all, delete-orphan"
    )

    @property
    def password(self):
        raise AttributeError('password is not a readable attribute')

    @password.setter
    def password(self, password):
        self.passhash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.passhash, password)

    def __repr__(self):
        return f'<User {self.username}>'


class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200), nullable=True)

    chapters = db.relationship(
        'Chapter',
        backref='subject',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<Subject {self.name}>'


class Chapter(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(
        db.Integer, db.ForeignKey('subject.id'), nullable=False
    )
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200), nullable=True)

    quizzes = db.relationship(
        'Quiz',
        backref='chapter',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<Chapter {self.name}>'


class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    chapter_id = db.Column(
        db.Integer, db.ForeignKey('chapter.id'), nullable=False
    )
    date_of_quiz = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.Integer, nullable=False)
    title = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200), nullable=True)

    questions = db.relationship(
        'Question',
        backref='quiz',
        lazy=True,
        cascade="all, delete-orphan"
    )
    attempts = db.relationship(
        'Attempt',
        backref='quiz',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<Quiz {self.title}>'


class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    question_text = db.Column(db.String(200), nullable=False)

    options = db.relationship(
        'Option',
        backref='question',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<Question {self.question_text}>'


class Option(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(
        db.Integer, db.ForeignKey('question.id'), nullable=False
    )
    option_text = db.Column(db.String(200), nullable=False)
    is_correct = db.Column(db.Boolean, default=False, nullable=False)

    submissions = db.relationship(
        'Submission',
        backref='option',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<Option {self.option_text}>'


class Attempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    time_stamp = db.Column(db.DateTime, nullable=False)
    submissions = db.relationship(
        'Submission',
        backref='attempt',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<Attempt {self.id}>'


class Submission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer, db.ForeignKey('user.id'), nullable=False
    )
    attempt_id = db.Column(
        db.Integer, db.ForeignKey('attempt.id'), nullable=False
    )
    option_id = db.Column(
        db.Integer, db.ForeignKey('option.id'), nullable=False
    )

    def __repr__(self):
        return f'<Submission {self.id}>'

