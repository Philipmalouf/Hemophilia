from flask import Flask, render_template, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from admin_models import db, create_default_admin
from admin_auth import admin_auth
from admin import admin
import os

app = Flask(__name__, 
            template_folder='static/templates',
            static_folder='static')

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hemophilia_admin.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'

# Initialize database
db.init_app(app)

# Register blueprints
app.register_blueprint(admin_auth)
app.register_blueprint(admin)

# Routes for each page
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/events')
def events():
    return render_template('events.html')

@app.route('/hemophilia')
def hemophilia():
    return render_template('hemophilia.html')

@app.route('/patients')
def patients():
    return render_template('patients.html')

@app.route('/resources')
def resources():
    return render_template('resources.html')

@app.route('/support')
def support():
    return render_template('support.html')

@app.route('/symptoms')
def symptoms():
    return render_template('sysptoms.html')

# Serve static files (images, CSS, JS)
@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)

# Handle old paths for backward compatibility
@app.route('/ststic/templates/<path:filename>')
def old_templates(filename):
    return render_template(filename)

@app.route('/ststic/images/<path:filename>')
def old_images(filename):
    return send_from_directory('static/images', filename)

# Create database tables and default admin user
with app.app_context():
    db.create_all()
    create_default_admin()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
