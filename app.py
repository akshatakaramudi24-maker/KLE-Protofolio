from flask import Flask
from config import Config
from controllers.main_controller import main_blueprint
from controllers.api_controller import api_blueprint
from models.contact import ContactMessage

def create_app():
    # Configure Flask to use frontend folder for static files and templates for html
    app = Flask(
        __name__, 
        static_folder='frontend', 
        template_folder='templates'
    )
    app.config.from_object(Config)

    # Register MVC controller Blueprints
    app.register_blueprint(main_blueprint)
    app.register_blueprint(api_blueprint)

    # Initialize SQLite database tables on startup
    with app.app_context():
        ContactMessage.init_table()

    return app

app = create_app()

if __name__ == '__main__':
    # Run the server locally on port 5000
    app.run(debug=True, port=5000)
