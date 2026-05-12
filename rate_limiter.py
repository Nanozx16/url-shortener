from functools import wraps
from flask import request, jsonify
from collections import defaultdict
import time

request_counts = defaultdict(list)
RATE_LIMIT = 10
WINDOW = 60

def rate_limit(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        ip = request.remote_addr
        now = time.time()
        request_counts[ip] = [t for t in request_counts[ip] if now - t < WINDOW]
        if len(request_counts[ip]) >= RATE_LIMIT:
            return jsonify({'error': 'Rate limit exceeded'}), 429
        request_counts[ip].append(now)
        return f(*args, **kwargs)
    return decorated
