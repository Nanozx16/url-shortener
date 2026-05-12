from flask import Blueprint, request, jsonify
from models import db, URL
from flask_jwt_extended import jwt_required, get_jwt_identity
from shortener import shorten_url

bp = Blueprint('bulk', __name__)

@bp.route('/bulk-shorten', methods=['POST'])
@jwt_required()
def bulk_shorten():
    data = request.get_json()
    urls = data.get('urls', [])
    if not urls or len(urls) > 50:
        return jsonify({'error': 'Provide between 1 and 50 URLs'}), 400
    results = []
    for u in urls:
        try:
            url = shorten_url(u, user_id=get_jwt_identity())
            results.append({'original': u, 'short': url.short, 'status': 'ok'})
        except ValueError as e:
            results.append({'original': u, 'error': str(e), 'status': 'failed'})
    return jsonify(results)
