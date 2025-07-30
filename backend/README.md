# Quiz Master Application

## Overview

The backend for the Quiz Master Application is built using Flask and SQLAlchemy.
It provides a RESTful API for managing users, quizzes, and questions.

There are two flows for the application:

1. **User Flow**: Users can register, log in, and manage their profiles.
   They can participate in quizzes and view their results.
2. **Admin Flow**: Admins can manage users, quizzes, and questions.

## Models

- Role
- User
- Subject
- Chapter
- Quiz
- Question
- Option
- Submission
- Attempt

The APIs are built using Flask-Smorest and documented with OpenAPI 3.0 in the
[docs/openapi.json](docs/openapi.json) file.
