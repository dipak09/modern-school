from flask import request, render_template, redirect
from app.models.db import mysql

def students():
    cursor = mysql.connection.cursor()
    cursor.execute('SELECT * FROM students')
    students = cursor.fetchall()
    return render_template('students.html', students=students)

def add_student():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        grade = request.form['grade']
        
        cursor = mysql.connection.cursor()
        cursor.execute('INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)', (name, age, grade))
        mysql.connection.commit()
        
        return redirect('/students')
    
    return render_template('add_student.html')