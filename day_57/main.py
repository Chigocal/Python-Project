from flask import Flask, render_template
import requests


app = Flask(__name__)
response = requests.get("https://api.npoint.io/c790b4d5cab58020d391")
blog_data = response.json()

@app.route('/')
def home():
    return render_template("index.html", posts=blog_data)

@app.route('/blog/post/<int:num>')
def get_blog(num):
    return render_template("post.html", posts=blog_data, num=num)
    





if __name__ == "__main__":
    app.run(debug=True)
