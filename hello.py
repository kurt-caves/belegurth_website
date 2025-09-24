from flask import Flask, request,render_template
from markupsafe import escape

# creating the instance of the flask class
# the first argument is the name of the apps module or package __name__
# this is needed so that flask knows where to look for most cases
app = Flask(__name__)

# app is now an instance of the flask class and has 
# a method called route this is telling flask that
# the "/" URL should trigger our function
@app.route('/')
def index():
    return 'Index Page'

@app.route("/hello/")
@app.route('/hello/<name>')
def hello(name=None):
    return render_template('hello.html', person=name)


