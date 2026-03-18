from flask import Flask

app = Flask(__name__)
app.config['SECRET_KEY'] = 'I dont know мaybe the code word is caviar'

from FORM import routes