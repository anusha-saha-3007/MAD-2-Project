from models import (
    db,
    User,
    Subject,
    Chapter,
    Quiz,
    Question,
    Attempt,
    Option,
    Submission,
)
from flask_restx import Api, Resource, fields
from flask import request
from datetime import date


api = Api(version='1.0', title='My API',
          description='Quiz Master API',
          doc='/docs')


class ISODateFormat(fields.Raw):
    def format(self, value):
        return value.strftime('%Y-%m-%d')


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
    'id': fields.Integer(readOnly=True,
                         description='The unique identifier of a user')
})
# Define the API model for Subject
subject_model = api.model('Subject', {
    'name': fields.String(required=True,
                          description='The name of the subject'),
    'description': fields.String(description='The description of the subject')
})
subject_model_with_id = api.inherit('SubjectWithId', subject_model, {
    'id': fields.Integer(readOnly=True,
                         description='The unique identifier of a subject')
})
# Define the API model for Chapter
chapter_model = api.model('Chapter', {
    'subject_id': fields.Integer(
        required=True,
        description='The ID of the subject to which this chapter belongs'
    ),
    'name': fields.String(required=True,
                          description='The name of the chapter'),
    'description': fields.String(description='The description of the chapter')
})
chapter_model_with_id = api.inherit('ChapterWithId', chapter_model, {
    'id': fields.Integer(
        readOnly=True,
        description='The unique identifier of a chapter'
    )
})
# Define the API model for Quiz
quiz_model = api.model('Quiz', {
    'title': fields.String(required=True, description='The title of the quiz'),
    'description': fields.String(description='The description of the quiz'),
    'chapter_id': fields.Integer(
                required=True,
                description='The ID of the chapter this quiz belongs to'
    ),
    'date_of_quiz': ISODateFormat(
                required=True,
                description='The date of the quiz'
    ),
    'duration': fields.Integer(
        required=True,
        description='The duration of the quiz in minutes'
    )
})

quiz_model_with_id = api.inherit('QuizWithId', quiz_model, {
    'id': fields.Integer(
        readOnly=True,
        description='The unique identifier of a quiz'
    ),
    'chapter_id': fields.Integer(
        required=True,
        description='The ID of the chapter this quiz belongs to'
    ),

})

# Define the API model for Question
question_model = api.model('Question', {
    'quiz_id': fields.Integer(
        required=True,
        description='The ID of the quiz this question belongs to'
    ),
    'question_text': fields.String(
        required=True,
        description='The statement of the question'
    ),
})

question_model_with_id = api.inherit('QuestionWithId', question_model, {
    'id': fields.Integer(
        readOnly=True,
        description='The unique identifier of a question'
    ),
})
# Define the API model for Attempt
attempt_model = api.model('Attempt', {
    'quiz_id': fields.Integer(
                required=True,
                description='The ID of the quiz this attempt belongs to'
    ),
    'user_id': fields.Integer(
                required=True,
                description='The ID of the user who made this attempt'
    ),
    'time_stamp': fields.DateTime(
                required=True,
                description='The timestamp of when the attempt was made'
    ),
    'total_scored': fields.Integer(
                required=True,
                description='The total score achieved in this attempt'
    )
})
attempt_model_with_id = api.inherit('AttemptWithId', attempt_model, {
    'id': fields.Integer(
        readOnly=True,
        description='The unique identifier of an attempt'
    )
})
# Define the API model for Option
option_model = api.model('Option', {
    'question_id': fields.Integer(
        required=True,
        description='The ID of the question this option belongs to'
    ),
    'option_text': fields.String(
        required=True,
        description='The text of the option'
    ),
    'is_correct': fields.Boolean(
        required=True,
        description='Indicates if this option is the correct answer'
    )
})
option_model_with_id = api.inherit('OptionWithId', option_model, {
    'id': fields.Integer(
        readOnly=True,
        description='The unique identifier of an option'
    )
})

# Define the API model for Submission
submission_model = api.model('Submission', {
    'user_id': fields.Integer(
        required=True,
        description='The ID of the user who made this submission'
    ),
    'attempt_id': fields.Integer(
        required=True,
        description='The ID of the attempt this submission belongs to'
    ),
    'option_id': fields.Integer(
        required=True,
        description='The ID of the option selected in this submission'
    )
})
submission_model_with_id = api.inherit('SubmissionWithId', submission_model, {
    'id': fields.Integer(
        readOnly=True,
        description='The unique identifier of a submission'
    )
})


# Define the API model for Subject with Chapters
subject_with_chapters_model = api.inherit(
    'SubjectWithChapters', subject_model, {
        'chapters': fields.List(
            fields.Nested(chapter_model),
            description='List of chapters in the subject'
        )
    }
)

# Define the API model for Chapter with Quizzes
chapter_with_quizzes_model = api.inherit(
    'ChapterWithQuizzes',
    chapter_model_with_id, {
        'quizzes': fields.List(
            fields.Nested(quiz_model),
            description='List of quizzes in the chapter'
        )
    }
)

# Define the API model for Quiz with Questions
quiz_with_questions_model = api.inherit(
    'QuizWithQuestions',
    quiz_model_with_id,
    {
        'questions': fields.List(
            fields.Nested(question_model),
            description='List of questions in the quiz'
        )
    }
)

# Define the API model for Question with Options
question_with_options_model = api.inherit(
    'QuestionWithOptions',
    question_model_with_id,
    {
        'options': fields.List(
            fields.Nested(option_model),
            description='List of options for the question'
        )
    }
)
# Define the API model for User with Submissions
user_with_submissions_model = api.inherit(
    'UserWithSubmissions',
    user_model_with_id,
    {
        'submissions': fields.List(
            fields.Nested(submission_model),
            description='List of submissions made by the user'
        )
    }
)

# Define the API model for User with Attempts
user_with_attempts_model = api.inherit(
    'UserWithAttempts',
    user_model_with_id,
    {
        'attempts': fields.List(
            fields.Nested(attempt_model),
            description='List of attempts made by the user'
        )
    }
)

# Define the API model for Quiz with Attempts
quiz_with_attempts_model = api.inherit(
    'QuizWithAttempts',
    quiz_model_with_id,
    {
        'attempts': fields.List(
            fields.Nested(attempt_model),
            description='List of attempts made for the quiz'
        )
    }
)
# Define the API model for Attempt with Submissions
attempt_with_submissions_model = api.inherit(
    'AttemptWithSubmissions',
    attempt_model_with_id,
    {
        'submissions': fields.List(
            fields.Nested(submission_model),
            description='List of submissions made in the attempt'
        )
    }
)
# Define the API model for Submission with Option
submission_with_option_model = api.inherit(
    'SubmissionWithOption',
    submission_model_with_id,
    {
        'option': fields.Nested(
            option_model,
            description='The option selected in the submission'
        )
    }
)

ns_user = api.namespace('users', description='User operations')


@ns_user.route('/')
class UserList(Resource):
    @ns_user.doc('list_users')
    @ns_user.marshal_list_with(user_model_with_id)
    def get(self):
        """List all users"""
        users = User.query.all()
        return users

    @ns_user.doc('create_user')
    @ns_user.expect(user_model)
    @ns_user.marshal_with(user_model_with_id, code=201)
    def post(self):
        """Create a new user"""
        data = api.payload

        new_user = User(
            username=data['username'],
            email=data['email'],
            password=data['password']
        )
        db.session.add(new_user)
        db.session.commit()
        return new_user, 201


@ns_user.route('/<int:id>')
@ns_user.response(404, 'User not found')
@ns_user.param('id', 'The user identifier')
class UserResource(Resource):
    @ns_user.doc('get_user')
    @ns_user.marshal_with(user_model_with_id)
    def get(self, id):
        """Fetch a user given its identifier"""
        user = User.query.get_or_404(id)
        return user

    @ns_user.doc('delete_user')
    def delete(self, id):
        """Delete a user given its identifier"""
        user = User.query.get_or_404(id)
        db.session.delete(user)
        db.session.commit()
        return '', 204

    @ns_user.doc('update_user')
    @ns_user.expect(user_model)
    @ns_user.marshal_with(user_model_with_id)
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
        new_subject = Subject(
            name=data['name'],
            description=data.get('description')
        )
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
        new_chapter = Chapter(
            subject_id=data['subject_id'],
            name=data['name'],
            description=data.get('description')
        )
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
        chapter_id = request.args.get('chapter_id', type=int)
        if chapter_id:
            """List all quizzes for a specific chapter"""
            return Quiz.query.filter_by(chapter_id=chapter_id).all()
        return Quiz.query.all()

    @ns_quiz.doc('create_quiz')
    @ns_quiz.expect(quiz_model)
    @ns_quiz.marshal_with(quiz_model_with_id, code=201)
    def post(self):
        """Create a new quiz"""
        data = api.payload
        quiz_date = date.fromisoformat(data['date_of_quiz'])
        new_quiz = Quiz(
            title=data['title'],
            description=data.get('description'),
            date_of_quiz=quiz_date,
            duration=data['duration'],
            chapter_id=data['chapter_id']
        )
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

        quiz_date = date.fromisoformat(data['date_of_quiz'])
        quiz = Quiz.query.get_or_404(id)
        quiz.title = data['title']
        quiz.description = data.get('description')
        quiz.date_of_quiz = quiz_date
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
        quiz_id = request.args.get('quiz_id', type=int)
        if quiz_id:
            """List all questions for a specific quiz"""
            return Question.query.filter_by(quiz_id=quiz_id).all()
        # If no quiz_id is provided, return all questions
        questions = Question.query.all()
        return questions

    @ns_question.doc('create_question')
    @ns_question.expect(question_model)
    @ns_question.marshal_with(question_model_with_id, code=201)
    def post(self):
        """Create a new question"""
        data = api.payload
        new_question = Question(
            quiz_id=data['quiz_id'],
            question_text=data['question_text'],
        )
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
        new_attempt = Attempt(
            quiz_id=data['quiz_id'],
            user_id=data['user_id'],
            time_stamp=data['time_stamp'],
            total_scored=data['total_scored']
        )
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


ns_option = api.namespace('options', description='Option operations')


@ns_option.route('/')
class OptionList(Resource):
    @ns_option.doc('list_options')
    @ns_option.marshal_list_with(option_model_with_id)
    def get(self):
        """List all options"""
        options = Option.query.all()
        return options

    @ns_option.doc('create_option')
    @ns_option.expect(option_model)
    @ns_option.marshal_with(option_model_with_id, code=201)
    def post(self):
        """Create a new option"""
        data = api.payload
        new_option = Option(
            question_id=data['question_id'],
            option_text=data['option_text'],
            is_correct=data['is_correct']
        )
        db.session.add(new_option)
        db.session.commit()
        return new_option, 201


@ns_option.route('/<int:id>')
@ns_option.response(404, 'Option not found')
@ns_option.param('id', 'The option identifier')
class OptionResource(Resource):
    @ns_option.doc('get_option')
    @ns_option.marshal_with(option_model_with_id)
    def get(self, id):
        """Fetch an option given its identifier"""
        option = Option.query.get_or_404(id)
        return option

    @ns_option.doc('delete_option')
    def delete(self, id):
        """Delete an option given its identifier"""
        option = Option.query.get_or_404(id)
        db.session.delete(option)
        db.session.commit()
        return '', 204

    @ns_option.doc('update_option')
    @ns_option.expect(option_model)
    @ns_option.marshal_with(option_model_with_id)
    def put(self, id):
        """Update an option given its identifier"""
        data = api.payload
        option = Option.query.get_or_404(id)
        option.question_id = data['question_id']
        option.option_text = data['option_text']
        option.is_correct = data['is_correct']
        db.session.commit()
        return option


ns_submission = api.namespace(
    'submissions', description='Submission operations'
)


@ns_submission.route('/')
class SubmissionList(Resource):
    @ns_submission.doc('list_submissions')
    @ns_submission.marshal_list_with(submission_model_with_id)
    def get(self):
        """List all submissions"""
        submissions = Submission.query.all()
        return submissions

    @ns_submission.doc('create_submission')
    @ns_submission.expect(submission_model)
    @ns_submission.marshal_with(submission_model_with_id, code=201)
    def post(self):
        """Create a new submission"""
        data = api.payload
        new_submission = Submission(
            user_id=data['user_id'],
            attempt_id=data['attempt_id'],
            option_id=data['option_id']
        )
        db.session.add(new_submission)
        db.session.commit()
        return new_submission, 201


@ns_submission.route('/<int:id>')
@ns_submission.response(404, 'Submission not found')
@ns_submission.param('id', 'The submission identifier')
class SubmissionResource(Resource):
    @ns_submission.doc('get_submission')
    @ns_submission.marshal_with(submission_model_with_id)
    def get(self, id):
        """Fetch a submission given its identifier"""
        submission = Submission.query.get_or_404(id)
        return submission
