from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from functools import wraps
from admin_models import db, AdminUser
from datetime import datetime
import os

admin_auth = Blueprint('admin_auth', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_logged_in' not in session:
            return redirect(url_for('admin_auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_auth.route('/admin/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = AdminUser.query.filter_by(username=username, is_active=True).first()
        
        if user and user.check_password(password):
            session['admin_logged_in'] = True
            session['admin_user_id'] = user.id
            session['admin_username'] = user.username
            
            # Update last login
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            flash('Login successful!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template('admin/login.html')

@admin_auth.route('/admin/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully!', 'info')
    return redirect(url_for('admin_auth.login'))

@admin_auth.route('/admin/change-password', methods=['GET', 'POST'])
@login_required
def change_password():
    if request.method == 'POST':
        current_password = request.form.get('current_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')
        
        user = AdminUser.query.get(session['admin_user_id'])
        
        if not user.check_password(current_password):
            flash('Current password is incorrect!', 'error')
            return render_template('admin/change_password.html')
        
        if new_password != confirm_password:
            flash('New passwords do not match!', 'error')
            return render_template('admin/change_password.html')
        
        if len(new_password) < 6:
            flash('Password must be at least 6 characters long!', 'error')
            return render_template('admin/change_password.html')
        
        user.set_password(new_password)
        db.session.commit()
        
        flash('Password changed successfully!', 'success')
        return redirect(url_for('admin.dashboard'))
    
    return render_template('admin/change_password.html')

def create_default_admin():
    """Create default admin user if none exists"""
    if not AdminUser.query.first():
        admin = AdminUser(
            username='admin',
            email='admin@hemophilia-palestine.org'
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("Default admin user created: username=admin, password=admin123")
