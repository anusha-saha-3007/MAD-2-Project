from flask_cors import CORS
def config(app):
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///quizmaster.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['RESTX_MASK_SWAGGER'] = False
    app.config['RESTX_JSON'] = {'indent': 4}
    cors = CORS(app)
    return app
