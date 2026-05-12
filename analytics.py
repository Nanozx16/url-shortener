from flask import Blueprint, jsonify
from models import URL, Click, db
from sqlalchemy import func
from flask_jwt_extended import jwt_required, get_jwt_identity

bp = Blueprint('analytics', __name__)

@bp.route('/analytics/<code>')
@jwt_required()
def url_analytics(code):
    url = URL.query.filter_by(short=code).first_or_404()
    clicks_by_day = db.session.query(
        func.date(Click.clicked_at).label('date'),
        func.count(Click.id).label('count')
    ).filter_by(url_id=url.id).group_by(func.date(Click.clicked_at)).all()
    return jsonify({
        'total_clicks': url.clicks,
        'clicks_by_day': [{'date': str(r.date), 'count': r.count} for r in clicks_by_day]
    })

@bp.route('/analytics/top')
def top_urls():
    urls = URL.query.order_by(URL.clicks.desc()).limit(10).all()
    return jsonify([{'short': u.short, 'clicks': u.clicks} for u in urls])
