"""Builds the single Flask application: registers every blueprint and serves the page shell."""
from flask import Flask, render_template

from quickinspect import api, viewers
from quickinspect.catalog import ANNOTATION_CATEGORIES
from quickinspect.common import register_common, ws

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024 * 1024   # also caps backup uploads
for blueprint in api.BLUEPRINTS + viewers.BLUEPRINTS:
    app.register_blueprint(blueprint)


@app.get("/")
def index():
    """The single-page application shell."""
    return render_template("index.html", ann_cats=ANNOTATION_CATEGORIES)


run = register_common(app, ws, default_port=8000)
