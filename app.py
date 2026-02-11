from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

with open('faq_data.json', 'r') as f:
    faq_data = json.load(f)

def search_faq(query):
    query_lower = query.lower()
    scores = []
    
    for faq in faq_data['faqs']:
        score = sum(1 for kw in faq['keywords'] if kw in query_lower)
        if score > 0:
            scores.append((score, faq))
    
    scores.sort(reverse=True, key=lambda x: x[0])
    return [faq for _, faq in scores[:3]]

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/ask', methods=['POST'])
def ask():
    data = request.json
    query = data.get('question', '')
    
    if not query:
        return jsonify({'error': 'No question provided'}), 400
    
    results = search_faq(query)
    
    if results:
        return jsonify({'answers': results})
    else:
        return jsonify({'answers': [{'q': 'No match found', 'a': 'Please contact student services at info@university.edu or call (555) 123-4567.'}]})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
