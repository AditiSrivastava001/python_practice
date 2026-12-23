from flask import Flask, abort, render_template

from content import CATEGORIES, TOPICS, TOPICS_BY_SLUG


app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html", topics=TOPICS, categories=CATEGORIES)


@app.get("/topics/<slug>")
def topic_detail(slug):
    topic = TOPICS_BY_SLUG.get(slug)
    if topic is None:
        abort(404)
    return render_template("topic.html", topic=topic)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
