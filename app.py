from flask import Flask, render_template, request
from model import recommend

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = []

    if request.method == "POST":
        # 获得请求中带有的movie名字
        movie_name = request.form.get("movie")

        if movie_name:
            # 调用模型model的recommend函数
            recommendations = recommend(movie_name)

    return render_template("index.html", recommendations=recommendations)

if __name__ == "__main__":
    app.run(debug=True)