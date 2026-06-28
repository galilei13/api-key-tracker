from flask import Flask, request, jsonify, send_from_directory
import json
import os
import uuid
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data.json')


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def key_preview(api_key):
    if not api_key:
        return '—'
    if len(api_key) <= 8:
        return '•' * len(api_key)
    return api_key[:6] + '••••••' + api_key[-4:]


# ── Static files ──────────────────────────────────────────────────────────────

@app.route('/')
def serve_app():
    return send_from_directory(BASE_DIR, 'app.html')


@app.route('/index.html')
def serve_portfolio():
    return send_from_directory(BASE_DIR, 'index.html')


# ── API ───────────────────────────────────────────────────────────────────────

@app.route('/api/keys', methods=['GET'])
def get_keys():
    data = load_data()
    result = []
    for k in data:
        entry = {
            'id': k['id'],
            'name': k['name'],
            'key_preview': key_preview(k.get('api_key', '')),
            'limit_note': k.get('limit_note', ''),
            'reset_at': k.get('reset_at'),
            'created_at': k.get('created_at'),
        }
        result.append(entry)
    return jsonify(result)


@app.route('/api/keys/<key_id>/key', methods=['GET'])
def get_api_key(key_id):
    data = load_data()
    for k in data:
        if k['id'] == key_id:
            return jsonify({'api_key': k.get('api_key', '')})
    return jsonify({'error': 'Key not found'}), 404


@app.route('/api/keys', methods=['POST'])
def add_key():
    body = request.get_json(silent=True) or {}
    name = str(body.get('name', '')).strip()
    api_key = str(body.get('api_key', '')).strip()
    limit_note = str(body.get('limit_note', '')).strip()

    if not name or not api_key:
        return jsonify({'error': 'name and api_key are required'}), 400

    data = load_data()
    entry = {
        'id': str(uuid.uuid4()),
        'name': name,
        'api_key': api_key,
        'limit_note': limit_note,
        'reset_at': None,
        'created_at': datetime.now().isoformat(),
    }
    data.append(entry)
    save_data(data)

    entry_out = dict(entry)
    entry_out['key_preview'] = key_preview(api_key)
    del entry_out['api_key']
    return jsonify(entry_out), 201


@app.route('/api/keys/<key_id>', methods=['PUT'])
def update_key(key_id):
    body = request.get_json(silent=True) or {}
    data = load_data()
    for i, k in enumerate(data):
        if k['id'] == key_id:
            if 'name' in body:
                data[i]['name'] = str(body['name']).strip()
            if 'api_key' in body:
                data[i]['api_key'] = str(body['api_key']).strip()
            if 'limit_note' in body:
                data[i]['limit_note'] = str(body['limit_note'])
            if 'reset_at' in body:
                data[i]['reset_at'] = body['reset_at']
            save_data(data)
            out = {
                'id': data[i]['id'],
                'name': data[i]['name'],
                'key_preview': key_preview(data[i].get('api_key', '')),
                'limit_note': data[i].get('limit_note', ''),
                'reset_at': data[i].get('reset_at'),
                'created_at': data[i].get('created_at'),
            }
            return jsonify(out)
    return jsonify({'error': 'Key not found'}), 404


@app.route('/api/keys/<key_id>', methods=['DELETE'])
def delete_key(key_id):
    data = load_data()
    new_data = [k for k in data if k['id'] != key_id]
    if len(new_data) == len(data):
        return jsonify({'error': 'Key not found'}), 404
    save_data(new_data)
    return '', 204


@app.route('/api/keys/<key_id>/start-timer', methods=['POST'])
def start_timer(key_id):
    body = request.get_json(silent=True) or {}
    try:
        hours   = int(body.get('hours',   0))
        minutes = int(body.get('minutes', 0))
    except (TypeError, ValueError):
        return jsonify({'error': 'hours and minutes must be integers'}), 400

    total_seconds = hours * 3600 + minutes * 60
    if total_seconds <= 0:
        return jsonify({'error': 'Duration must be greater than zero'}), 400

    data = load_data()
    for i, k in enumerate(data):
        if k['id'] == key_id:
            data[i]['reset_at'] = datetime.now().timestamp() + total_seconds
            save_data(data)
            out = {
                'id': data[i]['id'],
                'name': data[i]['name'],
                'key_preview': key_preview(data[i].get('api_key', '')),
                'limit_note': data[i].get('limit_note', ''),
                'reset_at': data[i]['reset_at'],
                'created_at': data[i].get('created_at'),
            }
            return jsonify(out)
    return jsonify({'error': 'Key not found'}), 404


if __name__ == '__main__':
    print('\n  API Key Tracker')
    print('  ────────────────────────────────')
    print('  http://localhost:5001')
    print('  Data stored in: data.json')
    print('  Press Ctrl+C to stop\n')
    app.run(debug=False, port=5001, host='127.0.0.1')
