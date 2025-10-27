from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to DevOps CI/CD Demo!",
        "status": "success",
        "version": "1.0.0"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "flask-app"
    })

@app.route('/api/info')
def info():
    return jsonify({
        "app": "DevOps Demo Application",
        "author": "Your Name",
        "environment": os.getenv("ENV", "development")
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)