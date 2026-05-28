from flask import Flask
import os
from datetime import datetime

app = Flask(__name__)

# Homepage
@app.route('/')
def home():
    version = os.getenv('APP_VERSION', 'v1.0.0')
    return f"Hello DevOps! Version: {version}\n"

# About page
@app.route('/about')
def about():
    return "This is my DevOps portfolio project. I built this with Flask!\n"

# Time page
@app.route('/time')
def show_time():
    now = datetime.now()
    return f"The current time is: {now}\n"

# Health check page (for monitoring)
@app.route('/health')
def health():
    return "OK\n"

# Status page
@app.route('/status')
def status():
    return "Server is running\n"

# Run the app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)