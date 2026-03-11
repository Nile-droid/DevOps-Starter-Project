from flask import Flask, jsonify
import os
import platform

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to the DevOps Starter Project!",
        "environment": "Development",
        "os": platform.system(),
        "release": platform.release(),
        "hostname": platform.node(),
        "status": "Healthy 🚀"
    })

@app.route('/health')
def health_check():
    return jsonify({"status": "OK"}), 200

if __name__ == '__main__':
    # Use the PORT environment variable if it exists, otherwise default to 5000
    port = int(os.environ.get('PORT', 5000))
    # Run the app on all available interfaces (0.0.0.0)
    app.run(host='0.0.0.0', port=port)
