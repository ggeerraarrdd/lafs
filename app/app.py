"""Landscape Architecture Film Series (LAFS) Web Application

This Flask application serves as a digital archive and repository of past
installments of LAFS. It preserves and provides access to:

- Historical film series records and documentation
- Past film details and schedule information
- Archive of series data and materials
- Historical venue locations with map visualization

The application is deployed on AWS and can be accessed at https://l-a-f-s.org/.

Architecture:
- Flask web framework with signed-cookie sessions
- SQLite database with SQLAlchemy ORM
- Google Maps Platform integration
- Modular blueprint structure

Configuration:
- Environment variables for sensitive settings (SECRET_KEY, MAP_API_KEY)
- Development-friendly defaults (template auto-reload, disabled caching)
- Sessions kept in a cookie signed with SECRET_KEY, which must be set

The application uses blueprints to organize routes and functionality:
- main_bp: Core public-facing routes and views
"""

# Python Standard Library
import os

# Third-Party Libraries
from flask import Flask

# Local
from app.blueprints.main.routes import main_bp










# Configure application
app = Flask(__name__)

# Set secret key for session management
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

if not app.config['SECRET_KEY']:
    raise RuntimeError("SECRET_KEY is not set. See 'Configuration' in README.md.")

# Send the session cookie only over HTTPS, and not with other sites' form posts
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# Disable file caching and enable template auto-reloading
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
app.config['TEMPLATES_AUTO_RELOAD'] = True

# Refuse oversized requests; the site's own forms send under 100 bytes
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024

# Register blueprints for main and cms routes
app.register_blueprint(main_bp)


@app.after_request
def set_security_headers(response):
    """Add browser security headers to every response."""
    response.headers['Strict-Transport-Security'] = 'max-age=604800'  # one week
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    return response
