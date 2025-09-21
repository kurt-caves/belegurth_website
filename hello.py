from flask import Flask

# creating the instance of the flask class
# the first argument is the name of the apps module or package __name__
# this is needed so that flask knows where to look for most cases
app = Flask(__name__)

# app is now an instance of the flask class and has 
# a method called route this is telling flask that
# the "/" URL should trigger our function
@app.route("/")
def hello_world():
    return "<p>Hello World!<p>"

# if __name__ == "__main__":
#     app.run()
