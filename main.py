from flask import Flask, app
from app.models.db import init_db
from app.routes.web import web
from dotenv import load_dotenv

load_dotenv()


app = Flask(__name__)
app.secret_key= 'supersecretkey'

init_db(app)
app.register_blueprint(web)
if __name__ == '__main__':
    app.run(debug=True)