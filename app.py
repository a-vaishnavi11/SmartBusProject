from flask import Flask, render_template, redirect, url_for, session
from config import Config
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.tracking import tracking_bp
import os

app = Flask(__name__)
app.config.from_object(Config)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(tracking_bp, url_prefix='/tracking')

@app.route('/')
def index():
    if 'user_id' in session:
        if session.get('role') == 'admin':
            return redirect(url_for('admin.dashboard'))
        else:
            return redirect(url_for('tracking.passenger_dashboard'))
    return render_template('index.html')

if __name__ == '__main__':
    # Ensure directories exist
    os.makedirs(os.path.join(app.root_path, 'templates'), exist_ok=True)
    os.makedirs(os.path.join(app.root_path, 'static', 'css'), exist_ok=True)
    os.makedirs(os.path.join(app.root_path, 'static', 'js'), exist_ok=True)
    
    app.run(debug=True, port=5000)
