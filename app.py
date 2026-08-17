from flask import Flask, redirect, url_for, render_template
from flask_login import LoginManager, current_user

from config import Config
from extensions import db, login_manager

from models.user import User
from models.task import Task

from routes.auth_routes import auth
from routes.task_routes import task
from routes.api_routes import api


app = Flask(__name__)

# Load configuration
app.config.from_object(Config)


# Initialize extensions
db.init_app(app)
login_manager.init_app(app)

# If a user tries to access a protected page
# without logging in, redirect them to login.
login_manager.login_view = "auth.login"


# Load logged-in user
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Register blueprints
app.register_blueprint(auth)
app.register_blueprint(task)
app.register_blueprint(api)


# Create database tables
with app.app_context():
    db.create_all()


# Home page
@app.route("/")
def home():

    if current_user.is_authenticated:
        return redirect(url_for("task.dashboard"))

    return redirect(url_for("auth.login"))


# 404 Error Handler
@app.errorhandler(404)
def page_not_found(error):

    return render_template("404.html"), 404


# Run application
if __name__ == "__main__":
    app.run(debug=True)