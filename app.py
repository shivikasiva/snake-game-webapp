from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    print("🐍 Starting Snake Game Server...")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("📱 Use arrow keys to control the snake!")
    print("⭐ Press Ctrl+C to stop the server")
    print("-" * 50)
    app.run(debug=True, host='127.0.0.1', port=5000)
