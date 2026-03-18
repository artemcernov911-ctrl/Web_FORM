from flask import render_template, request, redirect, url_for
from FORM import app

dates=[]

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        city = request.form.get('city')
        hobbies = request.form.get('hobbies')
        age = request.form.get('age')
        if name and city and hobbies and age:
            dates.append({'name':name, 'city':city, 'hobbies':hobbies, 'age':age})
            return redirect(url_for('index'))
    return render_template('form.html', dates=dates)
