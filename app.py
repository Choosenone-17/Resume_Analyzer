from flask import Flask, render_template, request
import os
from utils import extract_text, analyze_all

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['resume']
    jd = request.form['jd']

    os.makedirs('uploads', exist_ok=True)
    path = os.path.join('uploads', file.filename)
    file.save(path)

    text = extract_text(path)
    result = analyze_all(text, jd)

    return render_template('result.html', data=result)

if __name__ == '__main__':
    app.run(debug=True)