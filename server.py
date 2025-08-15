# server.py (النسخة النهائية المصححة)

# 1. استدعاء المكتبات اللازمة
from flask import Flask, request, jsonify
import google.generativeai as genai

# 2. إعداد الخادم
# ### هنا تم التصحيح ###
app = Flask(name)

# 3. إعداد Gemini (ضعي مفتاحك هنا)
YOUR_API_KEY = "AIzaSyDKleMzEDDX5BCoyeQSDu6A4PjPKRvulIE"
genai.configure(api_key=YOUR_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')


# 4. إنشاء نقطة وصول (Endpoint) اسمها /ask
@app.route('/ask', methods=['POST'])
def ask_gemini():
    try:
        # 5. استقبال السؤال من التطبيق العميل
        data = request.get_json()
        prompt = data.get('prompt')

        if not prompt:
            return jsonify({"error": "No prompt provided"}), 400

        # 6. إرسال السؤال إلى Gemini
        response = model.generate_content(prompt)

        # 7. إعادة جواب Gemini إلى التطبيق العميل
        return jsonify({"response": response.text})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ### هنا تم التصحيح أيضاً ###
# هذا السطر ضروري لبعض خدمات الاستضافة
if name == 'main':
    app.run(host='0.0.0.0', port=5000)
