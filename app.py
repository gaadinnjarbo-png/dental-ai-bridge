from flask import Flask, request, jsonify
import google.generativeai as genai
import os

app = Flask(__name__)

# إعداد Gemini (المفتاح API_KEY موجود في إعدادات Render)
genai.configure(api_key=os.environ.get("API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        # التأكد من وصول الملف
        if 'image' not in request.files:
            return jsonify({"error": "No image provided"}), 400
        
        image_file = request.files['image']
        
        # قراءة الصورة
        image_data = image_file.read()
        
        # إرسال الطلب لـ Gemini
        response = model.generate_content([
            "حلل هذه الصورة لطب الأسنان وقدم تقريراً فنياً مختصراً ومفيداً.",
            {"mime_type": "image/jpeg", "data": image_data}
        ])
        
        return jsonify({"report": response.text})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
