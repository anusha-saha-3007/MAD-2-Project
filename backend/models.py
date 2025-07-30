import enum
import uuid

from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db


class Role(enum.Enum):
    USER = "user"
    ADMIN = "admin"


class User(db.Model):
    id = db.Column(
        db.String(32), primary_key=True, default=lambda: str(uuid.uuid4().hex)
    )
    name = db.Column(db.String(255), nullable=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    active = db.Column(db.Boolean(), default=True)

    role = db.Column(
        db.Enum(Role, name="role_enum"), nullable=False, default=Role.USER
    )

    @property
    def password(self):
        raise AttributeError("Password is not a readable attribute.")

    @password.setter
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    def verify_password(self, password):
        return check_password_hash(self.password_hash, password)

    attempts = db.relationship(
        "Attempt", backref="user", lazy=True, cascade="all, delete-orphan"
    )


class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), unique=True, nullable=False)
    description = db.Column(db.String(255))

    chapters = db.relationship(
        "Chapter", backref="subject", lazy=True, cascade="all, delete-orphan"
    )


class Chapter(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    subject_id = db.Column(
        db.Integer, db.ForeignKey("subject.id"), nullable=False
    )
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.String(255))

    quizzes = db.relationship(
        "Quiz", backref="chapter", lazy=True, cascade="all, delete-orphan"
    )


class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    chapter_id = db.Column(
        db.Integer, db.ForeignKey("chapter.id"), nullable=False
    )
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.String(255))
    date = db.Column(db.Date, nullable=False)
    duration = db.Column(db.Integer, nullable=False)  # Duration in minutes

    questions = db.relationship(
        "Question", backref="quiz", lazy=True, cascade="all, delete-orphan"
    )

    attempts = db.relationship(
        "Attempt", backref="quiz", lazy=True, cascade="all, delete-orphan"
    )


class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey("quiz.id"), nullable=False)
    text = db.Column(db.String(255), nullable=False)
    is_msq = db.Column(db.Boolean, default=False)
    """
    If `is_msq` is `True`, the question has multiple correct answers.
    If the user selects some of them, they get partial credit.
    If it is `False`, the question needs one correct answer.
    If multiple options are marked as correct, the user needs to select only
    one of them to get full credit.
    """

    options = db.relationship(
        "Option", backref="question", lazy=False, cascade="all, delete-orphan"
    )

    @property
    def answers(self):
        # type: ignore
        return [option for option in self.options if option.is_correct]

    @property
    def is_valid(self) -> bool:
        return len(self.answers) > 0

    def evaluate(self, selected_options: list["Option"]) -> float:
        """
        Evaluate the selected options against the correct answers.
        Returns the score (float).
        """
        if any(not option.is_correct for option in selected_options):
            return 0
        if self.is_msq:
            correct_answers = {option.id for option in self.answers}
            selected_answers = {option.id for option in selected_options}
            if len(correct_answers) == 0:
                return 0
            return len(selected_answers) / len(correct_answers)
        else:
            if len(selected_options) != 1:
                raise ValueError(
                    "For single-answer questions, "
                    "exactly one option must be selected."
                )
            selected_answer = selected_options[0]
            return float(selected_answer.is_correct)


class Option(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(
        db.Integer, db.ForeignKey("question.id"), nullable=False
    )
    text = db.Column(db.String(255), nullable=False)
    is_correct = db.Column(db.Boolean, default=False)

    submissions = db.relationship(
        "Submission", backref="option", lazy=True, cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Option {self.text}>"


class Attempt(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    quiz_id = db.Column(db.Integer, db.ForeignKey("quiz.id"), nullable=False)
    timestamp = db.Column(db.DateTime, default=db.func.current_timestamp())

    submissions = db.relationship(
        "Submission",
        backref="attempt",
        lazy=True,
        cascade="all, delete-orphan",
    )

    @property
    def score(self) -> float:
        """
        Calculate the total score for this attempt.
        Returns the total score as a float.
        """

        """
        Each attempt has a relation to the quiz it belongs to, and the
        submissions of each option made in it.

        The quiz has a relation to the questions, and each question has
        a evaluate method that takes a list of selected options for that
        question and returns the score for that question.

        We want to iterate over the questions in the quiz, get the
        submissions for each question, and then call the evaluate method
        for each question with the selected options from the submissions.

        The total score is the sum of the scores for each question.
        If there are no submissions, the score is 0.
        """

        score = 0
        for question in self.quiz.questions:  # type: ignore
            selected_options = [
                submission.option
                for submission in self.submissions  # type: ignore
                if submission.option.question_id == question.id
            ]
            if selected_options:
                score += question.evaluate(selected_options)
        return score


class Submission(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    attempt_id = db.Column(
        db.Integer, db.ForeignKey("attempt.id"), nullable=False
    )
    option_id = db.Column(
        db.Integer, db.ForeignKey("option.id"), nullable=False
    )
