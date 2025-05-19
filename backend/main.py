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

class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200), nullable=True)

    questions = db.relationship('Question', backref='quiz', lazy=True)

    def __repr__(self):
        return f'<Quiz {self.title}>'
    
class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    question_text = db.Column(db.String(200), nullable=False)
    answer = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f'<Question {self.question_text}>'
    
# Define the API model for Quiz
quiz_model = api.model('Quiz', {
    'title': fields.String(required=True, description='The title of the quiz'),
    'description': fields.String(description='The description of the quiz')
})

quiz_model_with_id = api.inherit('QuizWithId', quiz_model, {
    'id': fields.Integer(readOnly=True, description='The unique identifier of a quiz')
})

# Define the API model for Question
question_model = api.model('Question', {
    'quiz_id': fields.Integer(required=True, description='The ID of the quiz this question belongs to'),
    'question_text': fields.String(required=True, description='The text of the question'),
    'answer': fields.String(required=True, description='The answer to the question')
})

question_model_with_id = api.inherit('QuestionWithId', question_model, {
    'id': fields.Integer(readOnly=True, description='The unique identifier of a question')
})

# Define the API model for Quiz with Questions
quiz_with_questions_model = api.inherit('QuizWithQuestions', quiz_model, {
    'questions': fields.List(fields.Nested(question_model), description='List of questions in the quiz')
})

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
        new_quiz = Quiz(title=data['title'], description=data.get('description'))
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
    

with app.app_context():
    db.create_all()