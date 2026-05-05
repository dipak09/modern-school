from flask import Blueprint
from app.models.db import init_db
from app.controllers.auth_controller import login
from app.controllers.student_controller import students, add_student
from app.controllers.home_controller import home

web = Blueprint('web', __name__)

web.route('/')(home)
web.route('/login', methods=['GET', 'POST'])(login)
web.route('/students')(students)
web.route('/students/add', methods=['GET', 'POST'])(add_student)