from flask import Blueprint, request, jsonify
from models import db, URL
from flask_jwt_extended import jwt_required, get_jwt_identity

bp = Blueprint('manage', __name__)

@bp.route('/urls', methods=['GET'])
@jwt_required()
def list_urls():
    user_id = get_jwt_identity()
    page = request.args.get('page', 1, type=int)
    urls = URL.query.filter_by(user_id=user_id).paginate(page=page, per_page=20)
    return jsonify({
        'urls': [{'short': u.short, 'original': u.original, 'clicks': u.clicks} for u in urls.items],
        'total': urls.total,
        'pages': urls.pages,
        'page': urls.page
    })

@bp.route('/urls/<code>', methods=['DELETE'])
@jwt_required()
def delete_url(code):
    user_id = get_jwt_identity()
    url = URL.query.filter_by(short=code, user_id=user_id).first_or_404()
    db.session.delete(url)
    db.session.commit()
    return jsonify({'message': 'Deleted'})
