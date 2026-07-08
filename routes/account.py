from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models.user_account import UserAccount
from werkzeug.security import check_password_hash

account_bp = Blueprint('account', __name__, template_folder='../templates')


@account_bp.route('/account/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('wizard.individual'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        user = UserAccount.query.filter_by(public_email=email).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash(f'Welcome back, {user.display_name}!', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('wizard.individual'))
        else:
            flash('Invalid email or password.', 'danger')

    return render_template('account/login.html')


@account_bp.route('/account/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('home.index'))


@account_bp.route('/account/profile')
@login_required
def profile():
    return render_template('account/profile.html')


@account_bp.route('/account/roles')
@login_required
def roles():
    return render_template('account/roles.html')
