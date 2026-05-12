from flask import Blueprint, request, jsonify, redirect, abort
from models import URL
from shortener import shorten_url, record_click
from datetime import datetime

bp = Blueprint('urls', __name__)

@bp.route('/shorten', methods=['POST'])
def shorten():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400
    try:
        url = shorten_url(
            data['url'],
            custom_code=data.get('custom_code'),
            expires_at=data.get('expires_at')
        )
        return jsonify({'short': url.short, 'original': url.original}), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@bp.route('/<code>')
def redirect_url(code):
    url = URL.query.filter_by(short=code).first_or_404()
    if url.expires_at and url.expires_at < datetime.utcnow():
        abort(410)
    record_click(url, request)
    return redirect(url.original)

@bp.route('/stats/<code>')
def stats(code):
    url = URL.query.filter_by(short=code).first_or_404()
    return jsonify({
        'short': url.short,
        'original': url.original,
        'clicks': url.clicks,
        'created_at': url.created_at.isoformat()
    })
