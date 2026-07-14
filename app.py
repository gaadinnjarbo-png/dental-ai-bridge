from flask import Flask, request, jsonify
import google.generativeai as genai
import os

app = Flask(__name__)
genai.configure(api_key=os.environ.get("API_KEY")) # حطيت الـ API Key في الـ Settings تاع Render أحسن
model = genai.GenerativeModel('gemini-1.5-flash')

@app.route('/analyze', methods=['POST'])
def analyze():
    image_file = request.files['image']
    # هنا نبعث الصورة لـ Gemini ونرجع النتيجة
    response = model.generate_content(["حلل هذه الصورة لطب الأسنان", image_file.read()])
    return jsonify({"report": response.text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
