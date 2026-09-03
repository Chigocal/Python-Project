from flask import Flask, render_template
import requests
app = Flask(__name__)
url="https://api.npoint.io/674f5423f73deab1e9a7"
blog_data=requests.get(url).json()

@app.route("/home")
def home():
    return render_template("index.html",posts=blog_data)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/posts/<int:num>")
def get_blog(num):
    return render_template("post.html",num=num ,posts=blog_data )


if __name__ == "__main__":
    app.run(debug=True) 