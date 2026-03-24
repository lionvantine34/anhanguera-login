from flask import Flask, request, jsonify, redirect
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# Path to login.json
JSON_PATH = os.path.join(os.path.dirname(__file__), 'login.json')

@app.route('/')
def home():
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        # Serve frontend or redirect to main index.html if in same project
        return '''
        <!DOCTYPE html>
        <html>
        <head><title>WiFi Login</title></head>
        <body>
            <h1>WiFi Captive Portal Login</h1>
            <form action="/login" method="post">
                Username: <input type="text" name="username"><br>
                Password: <input type="password" name="password"><br>
                <input type="submit" value="Login">
            </form>
        </body>
        </html>
        '''
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            return jsonify({'success': False, 'message': 'Username and password required'}), 400
        
        # Load users from JSON
        try:
            with open(JSON_PATH, 'r') as f:
                data = json.load(f)
            users = data.get('users', [])
        except FileNotFoundError:
            return jsonify({'success': False, 'message': 'Login data not found'}), 500
        except json.JSONDecodeError:
            return jsonify({'success': False, 'message': 'Invalid login data'}), 500
        
        # Check credentials
        for user in users:
            if user.get('username') == username and user.get('password') == password:
                # Success - for WiFi portal, redirect to success page or external
                return redirect('http://www.google.com')  # Simulate WiFi auth complete
        
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
