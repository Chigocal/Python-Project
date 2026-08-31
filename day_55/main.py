from flask import Flask

app = Flask(__name__)

def make_bold(function):
    def wrapper():
        return "<b>" + function() + "</b>"
    return wrapper

def make_emphasis(function):
    def wrapper():
        return "<em>" + function() + "</em>"
    return wrapper

def make_underlined(function):
    def wrapper():
        return "<u>" + function() + "</u>"
    return wrapper

@app.route("/")
def hello_world():
    return '<h1 style="text-align: center">Hello World!</h1>' \
            '<p>This is a paragraph</p>' \
            '<img src="https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExN280Y3RxemszOTJsNnVybzRsZndvNzVkZHo3NHYzMXlsbXh1M2U3YyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/K1tgb1IUeBOgw/giphy.gif" width=200>'

@app.route("/bye")
@make_bold
@make_emphasis
@make_underlined
def bye():
    return "Bye"
   
# @app.route("/<name>")
# def greet(name):
#     return f"How are you doing today {name}"


if __name__ == "__main__":
    app.run(debug=True)