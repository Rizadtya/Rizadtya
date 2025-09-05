from quart import Blueprint
from quart import render_template

frontend = Blueprint('frontend', __name__)

@frontend.route("/")
async def home():
    return await render_template("home.html")

@frontend.route("/about")
async def about():
    return await render_template("about.html")

@frontend.route("/project")
async def project():
    return await render_template("project.html")

@frontend.route("/contact")
async def contact():
    return await render_template("contact.html")

@frontend.route("/ya")
async def ya(): # bodo amat ajg
    return await render_template("ya.html")

# TODO: 404 handler?