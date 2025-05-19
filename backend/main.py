from flask import Flask
from flask_restx import Api, Resource, fields
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///quizmaster.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['RESTX_MASK_SWAGGER'] = False
app.config['RESTX_JSON'] = {'indent': 4}

# Enable CORS for frontend dev server only
CORS(app, methods=['GET', 'POST', 'PUT', 'DELETE'])

api = Api(app, version='1.0', title='My API',
          description='Quiz Master API',
          doc='/docs')

db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    attempts = db.relationship('Attempt', backref='user', lazy=True)

    def __repr__(self):
        return f'<User {self.username}>'


class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200), nullable=True)

    chapters = db.relationship('Chapter', backref='subject', lazy=True)

    def __repr__(self):
        return f'<Subject {self.name}>'
    

class Chapter(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id'), nullable=False)
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200), nullable=True)

    quizzes = db.relationship('Quiz', backref='chapter', lazy=True)

    def __repr__(self):
        return f'<Chapter {self.name}>'


class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    chapter_id = db.Column(db.Integer, db.ForeignKey('chapter.id'), nullable=False)
    date_of_quiz = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.Integer, nullable=False)  
    title = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200), nullable=True)

    questions = db.relationship('Question', backref='quiz', lazy=True)
    attempts = db.relationship('Attempt', backref='quiz', lazy=True)
    def __repr__(self):
        return f'<Quiz {self.title}>'
    

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    question_text = db.Column(db.String(200), nullable=False)
    answer = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f'<Question {self.question_text}>'
    

class Attempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    time_stamp = db.Column(db.DateTime, nullable=False)
    total_scored = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<Attempt {self.id}>'
    

# Define the API model for User
user_model = api.model('User', {
    'username': fields.String(
        required=True,
        description='The username of the user'
    ),
    'email': fields.String(required=True, description='The email of the user'),
    'password': fields.String(
        required=True,
        description='The password of the user'
    )
})
user_model_with_id = api.inherit('UserWithId', user_model, {
    'id': fields.Integer(readOnly=True, description='The unique identifier of a user')
})
# Define the API model for Subject
subject_model = api.model('Subject', {
    'name': fields.String(required=True, description='The name of the subject'),
    'description': fields.String(description='The description of the subject')
})
subject_model_with_id = api.inherit('SubjectWithId', subject_model, {
    'id': fields.Integer(readOnly=True, description='The unique identifier of a subject')
})
# Define the API model for Chapter
chapter_model = api.model('Chapter', {
    'subject_id': fields.Integer(required=True, description='The ID of the subject to which this chapter belongs'),
    'name': fields.String(required=True, description='The name of the chapter'),
    'description': fields.String(description='The description of the chapter')
})
chapter_model_with_id = api.inherit('ChapterWithId', chapter_model, {
    'id': fields.Integer(readOnly=True, description='The unique identifier of a chapter')
})
# Define the API model for Quiz
quiz_model = api.model('Quiz', {
    'title': fields.String(required=True, description='The title of the quiz'),
    'description': fields.String(description='The description of the quiz'),
    'date_of_quiz': fields.DateTime(required=True, description='The date of the quiz'),
    'duration': fields.Integer(required=True, description='The duration of the quiz in minutes')
})

quiz_model_with_id = api.inherit('QuizWithId', quiz_model, {
    'id': fields.Integer(readOnly=True, description='The unique identifier of a quiz')
})

# Define the API model for Question
question_model = api.model('Question', {
    'quiz_id': fields.Integer(required=True, description='The ID of the quiz this question belongs to'),
    'question_text': fields.String(required=True, description='The statement of the question'),
    'answer': fields.String(required=True, description='The answer to the question')
})

question_model_with_id = api.inherit('QuestionWithId', question_model, {
    'id': fields.Integer(readOnly=True, description='The unique identifier of a question')
})
# Define the API model for Attempt
attempt_model = api.model('Attempt', {
    'quiz_id': fields.Integer(required=True, description='The ID of the quiz this attempt belongs to'),
    'user_id': fields.Integer(required=True, description='The ID of the user who made this attempt'),
    'time_stamp': fields.DateTime(required=True, description='The timestamp of when the attempt was made'),
    'total_scored': fields.Integer(required=True, description='The total score achieved in this attempt')
})
attempt_model_with_id = api.inherit('AttemptWithId', attempt_model, {
    'id': fields.Integer(readOnly=True, description='The unique identifier of an attempt')
})


# Define the API model for Subject with Chapters
subject_with_chapters_model = api.inherit('SubjectWithChapters', subject_model, {
    'chapters': fields.List(fields.Nested(chapter_model), description='List of chapters in the subject')
})  #helps to created nested structure within subject having different chapters

# Define the API model for Chapter with Quizzes
chapter_with_quizzes_model = api.inherit('ChapterWithQuizzes', chapter_model_with_id, {
    'quizzes': fields.List(fields.Nested(quiz_model), description='List of quizzes in the chapter')
})

# Define the API model for Quiz with Questions
quiz_with_questions_model = api.inherit('QuizWithQuestions', quiz_model_with_id, {
    'questions': fields.List(fields.Nested(question_model), description='List of questions in the quiz')
})

# Define the API model for Quiz with Attempts
quiz_with_attempts_model = api.inherit('QuizWithAttempts', quiz_model_with_id, {
    'attempts': fields.List(fields.Nested(attempt_model), description='List of attempts made for the quiz')
})

# Define the API model for User with Attempts
user_with_attempts_model = api.inherit('UserWithAttempts', user_model_with_id, {
    'attempts': fields.List(fields.Nested(attempt_model), description='List of attempts made by the user')
})

ns_quiz = api.namespace('users', description='User operations')


@ns_quiz.route('/')
class UserList(Resource):
    @ns_quiz.doc('list_users')
    @ns_quiz.marshal_list_with(user_model_with_id)
    def get(self):
        """List all users"""
        users = User.query.all()
        return users

    @ns_quiz.doc('create_user')
    @ns_quiz.expect(user_model)
    @ns_quiz.marshal_with(user_model_with_id, code=201)
    def post(self):
        """Create a new user"""
        data = api.payload
        new_user = User(username=data['username'], email=data['email'], password=data['password'])
        db.session.add(new_user)
        db.session.commit()
        return new_user, 201
    
@ns_quiz.route('/<int:id>')
@ns_quiz.response(404, 'User not found')
@ns_quiz.param('id', 'The user identifier')
class UserResource(Resource):
    @ns_quiz.doc('get_user')
    @ns_quiz.marshal_with(user_model_with_id)
    def get(self, id):
        """Fetch a user given its identifier"""
        user = User.query.get_or_404(id)
        return user

    @ns_quiz.doc('delete_user')
    def delete(self, id):
        """Delete a user given its identifier"""
        user = User.query.get_or_404(id)
        db.session.delete(user)
        db.session.commit()
        return '', 204

    @ns_quiz.doc('update_user')
    @ns_quiz.expect(user_model)
    @ns_quiz.marshal_with(user_model_with_id)
    def put(self, id):
        """Update a user given its identifier"""
        data = api.payload
        user = User.query.get_or_404(id)
        user.username = data['username']
        user.email = data['email']
        user.password = data['password']
        db.session.commit()
        return user

ns_subject = api.namespace('subjects', description='Subject operations')

@ns_subject.route('/')
class SubjectList(Resource):
    @ns_subject.doc('list_subjects')
    @ns_subject.marshal_list_with(subject_model_with_id)
    def get(self):
        """List all subjects"""
        subjects = Subject.query.all()
        return subjects

    @ns_subject.doc('create_subject')
    @ns_subject.expect(subject_model)
    @ns_subject.marshal_with(subject_model_with_id, code=201)
    def post(self):
        """Create a new subject"""
        data = api.payload
        new_subject = Subject(name=data['name'], description=data.get('description'))
        db.session.add(new_subject)
        db.session.commit()
        return new_subject, 201
@ns_subject.route('/<int:id>')
@ns_subject.response(404, 'Subject not found')
@ns_subject.param('id', 'The subject identifier')
class SubjectResource(Resource):
    @ns_subject.doc('get_subject')
    @ns_subject.marshal_with(subject_model_with_id)
    def get(self, id):
        """Fetch a subject given its unique identifier"""
        subject = Subject.query.get_or_404(id)
        return subject

    @ns_subject.doc('delete_subject')
    def delete(self, id):
        """Delete a subject given its unique identifier"""
        subject = Subject.query.get_or_404(id)
        db.session.delete(subject)
        db.session.commit()
        return '', 204

    @ns_subject.doc('update_subject')
    @ns_subject.expect(subject_model)
    @ns_subject.marshal_with(subject_model_with_id)
    def put(self, id):
        """Update a subject given its identifier"""
        data = api.payload
        subject = Subject.query.get_or_404(id)
        subject.name = data['name']
        subject.description = data.get('description')
        db.session.commit()
        return subject
    
ns_chapter = api.namespace('chapters', description='Chapter operations')

@ns_chapter.route('/')
class ChapterList(Resource):
    @ns_chapter.doc('list_chapters')
    @ns_chapter.marshal_list_with(chapter_model_with_id)
    def get(self):
        """List all chapters"""
        chapters = Chapter.query.all()
        return chapters

    @ns_chapter.doc('create_chapter')
    @ns_chapter.expect(chapter_model)
    @ns_chapter.marshal_with(chapter_model_with_id, code=201)
    def post(self):
        """Create a new chapter"""
        data = api.payload
        new_chapter = Chapter(subject_id=data['subject_id'], name=data['name'], description=data.get('description'))
        db.session.add(new_chapter)
        db.session.commit()
        return new_chapter, 201
@ns_chapter.route('/<int:id>')
@ns_chapter.response(404, 'Chapter not found')
@ns_chapter.param('id', 'The chapter identifier')
class ChapterResource(Resource):
    @ns_chapter.doc('get_chapter')
    @ns_chapter.marshal_with(chapter_model_with_id)
    def get(self, id):
        """Fetch a chapter given its identifier"""
        chapter = Chapter.query.get_or_404(id)
        return chapter

    @ns_chapter.doc('delete_chapter')
    def delete(self, id):
        """Delete a chapter given its identifier"""
        chapter = Chapter.query.get_or_404(id)
        db.session.delete(chapter)
        db.session.commit()
        return '', 204

    @ns_chapter.doc('update_chapter')
    @ns_chapter.expect(chapter_model)
    @ns_chapter.marshal_with(chapter_model_with_id)
    def put(self, id):
        """Update a chapter given its identifier"""
        data = api.payload
        chapter = Chapter.query.get_or_404(id)
        chapter.subject_id = data['subject_id']
        chapter.name = data['name']
        chapter.description = data.get('description')
        db.session.commit()
        return chapter
    
ns_quiz = api.namespace('quizzes', description='Quiz operations')

@ns_quiz.route('/')
class QuizList(Resource):
    @ns_quiz.doc('list_quizzes')
    @ns_quiz.marshal_list_with(quiz_model_with_id)
    def get(self):
        """List all quizzes"""
        quizzes = Quiz.query.all()
        return quizzes

    @ns_quiz.doc('create_quiz')
    @ns_quiz.expect(quiz_model)
    @ns_quiz.marshal_with(quiz_model_with_id, code=201)
    def post(self):
        """Create a new quiz"""
        data = api.payload
        new_quiz = Quiz(title=data['title'], description=data.get('description'), date_of_quiz=data['date_of_quiz'], duration=data['duration'])
        db.session.add(new_quiz)
        db.session.commit()
        return new_quiz, 201


@ns_quiz.route('/<int:id>')
@ns_quiz.response(404, 'Quiz not found')
@ns_quiz.param('id', 'The quiz identifier')
class QuizResource(Resource):
    @ns_quiz.doc('get_quiz')
    @ns_quiz.marshal_with(quiz_model_with_id)
    def get(self, id):
        """Fetch a quiz given its identifier"""
        quiz = Quiz.query.get_or_404(id)
        return quiz

    @ns_quiz.doc('delete_quiz')
    def delete(self, id):
        """Delete a quiz given its identifier"""
        quiz = Quiz.query.get_or_404(id)
        db.session.delete(quiz)
        db.session.commit()
        return '', 204
    @ns_quiz.doc('update_quiz')
    @ns_quiz.expect(quiz_model)
    @ns_quiz.marshal_with(quiz_model_with_id)
    def put(self, id):
        """Update a quiz given its identifier"""
        data = api.payload
        quiz = Quiz.query.get_or_404(id)
        quiz.title = data['title']
        quiz.description = data.get('description')
        quiz.date_of_quiz = data['date_of_quiz']
        quiz.duration = data['duration'] 
        db.session.commit()
        return quiz
    
ns_question = api.namespace('questions', description='Question operations')

@ns_question.route('/')
class QuestionList(Resource):
    @ns_question.doc('list_questions')
    @ns_question.marshal_list_with(question_model_with_id)
    def get(self):
        """List all questions"""
        questions = Question.query.all()
        return questions

    @ns_question.doc('create_question')
    @ns_question.expect(question_model)
    @ns_question.marshal_with(question_model_with_id, code=201)
    def post(self):
        """Create a new question"""
        data = api.payload
        new_question = Question(quiz_id=data['quiz_id'], question_text=data['question_text'], answer=data['answer'])
        db.session.add(new_question)
        db.session.commit()
        return new_question, 201

@ns_question.route('/<int:id>')
@ns_question.response(404, 'Question not found')
@ns_question.param('id', 'The question identifier')
class QuestionResource(Resource):
    @ns_question.doc('get_question')
    @ns_question.marshal_with(question_model_with_id)
    def get(self, id):
        """Fetch a question given its identifier"""
        question = Question.query.get_or_404(id)
        return question

    @ns_question.doc('delete_question')
    def delete(self, id):
        """Delete a question given its identifier"""
        question = Question.query.get_or_404(id)
        db.session.delete(question)
        db.session.commit()
        return '', 204

    @ns_question.doc('update_question')
    @ns_question.expect(question_model)
    @ns_question.marshal_with(question_model_with_id)
    def put(self, id):
        """Update a question given its identifier"""
        data = api.payload
        question = Question.query.get_or_404(id)
        question.quiz_id = data['quiz_id']
        question.question_text = data['question_text']
        question.answer = data['answer']
        db.session.commit()
        return question

ns_attempt = api.namespace('attempts', description='Attempt operations')
@ns_attempt.route('/')
class AttemptList(Resource):
    @ns_attempt.doc('list_attempts')
    @ns_attempt.marshal_list_with(attempt_model_with_id)
    def get(self):
        """List of all attempts"""
        attempts = Attempt.query.all()
        return attempts

    @ns_attempt.doc('create_attempt')
    @ns_attempt.expect(attempt_model)
    @ns_attempt.marshal_with(attempt_model_with_id, code=201)
    def post(self):
        """Create a new attempt"""
        data = api.payload
        new_attempt = Attempt(quiz_id=data['quiz_id'], user_id=data['user_id'], time_stamp=data['time_stamp'], total_scored=data['total_scored'])
        db.session.add(new_attempt)
        db.session.commit()
        return new_attempt, 201
@ns_attempt.route('/<int:id>')
@ns_attempt.response(404, 'Attempt not found')
@ns_attempt.param('id', 'The attempt identifier')
class AttemptResource(Resource):
    @ns_attempt.doc('get_attempt')
    @ns_attempt.marshal_with(attempt_model_with_id)
    def get(self, id):
        """Fetch an attempt given its identifier"""
        attempt = Attempt.query.get_or_404(id)
        return attempt

    

with app.app_context():
    db.create_all()