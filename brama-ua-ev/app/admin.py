from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import current_user
from .forms import UserForm, ContentForm
from .models import User, Content
from . import db

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin')
def admin_dashboard():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash('Access denied.', 'danger')
        return redirect(url_for('main.index'))
    return render_template('admin.html')

@admin_bp.route('/admin/users', methods=['GET', 'POST'])
def manage_users():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash('Access denied.', 'danger')
        return redirect(url_for('main.index'))
    
    form = UserForm()
    if form.validate_on_submit():
        # Logic to add/edit/delete users
        pass
    
    users = User.query.all()
    return render_template('admin_users.html', form=form, users=users)

@admin_bp.route('/admin/content', methods=['GET', 'POST'])
def manage_content():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash('Access denied.', 'danger')
        return redirect(url_for('main.index'))
    
    form = ContentForm()
    if form.validate_on_submit():
        # Logic to add/edit/delete content blocks
        pass
    
    content_blocks = Content.query.all()
    return render_template('admin_content.html', form=form, content_blocks=content_blocks)