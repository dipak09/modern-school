from flask import request, render_template, redirect, session
from app.models.db import mysql
import hashlib


def login():    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Hash the password using SHA-256
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        cursor = mysql.connection.cursor()
        cursor.execute('SELECT * FROM users WHERE username = %s AND password = %s', (username, hashed_password))
        user = cursor.fetchone()
        
        if user:
            session['user_id'] = user[0]  # Assuming the first column is the user ID
            return redirect('/dashboard')
        else:
            return render_template('login.html', error='Invalid username or password')
    
    return render_template('login.html')