from flask import Blueprint, render_template, redirect, url_for

bp = Blueprint('cors_tester', __name__)

@bp.route('/')
def index():
    """Redirect to CORS tester"""
    return redirect(url_for('cors_tester.cors_tester'))

@bp.route('/cors-tester')
def cors_tester():
    """CORS tester for testing other applications"""
    return render_template('cors_tester.html')