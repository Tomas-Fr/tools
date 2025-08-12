import os
from flask import Flask
from flask_cors import CORS

def create_app():
    # Set template and static folder paths
    template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'templates'))
    static_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'static'))
    
    app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
    app.config.from_object('config.Config')

    # Enable CORS for all origins (this is our testing tool)
    CORS(app, resources={r"/*": {"origins": "*"}})

    from .routes import cors_tester
    app.register_blueprint(cors_tester.bp)

    return app