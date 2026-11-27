"""Local Flask interface with optional authoritative Python JSON endpoints."""
from pathlib import Path
from flask import Flask,jsonify,request,send_from_directory
from recommender import Recommender
from chatbot import answer
from classifier import fit_classifier
from graph import build_graph

ROOT=Path(__file__).resolve().parent
app=Flask(__name__,static_folder=str(ROOT/'site'/'dist'),static_url_path='')
engine=Recommender();cv,model=fit_classifier(engine.docs)

@app.get('/')
def home():return send_from_directory(app.static_folder,'index.html')

@app.post('/api/recommend')
def recommend():
    body=request.get_json(silent=True) or {}
    return jsonify(engine.recommend(doc_id=body.get('id'),query=body.get('query')))

@app.post('/api/chat')
def chat():return jsonify(answer(engine,(request.get_json(silent=True) or {}).get('question','')))

@app.post('/api/classify')
def classify():
    text=(request.get_json(silent=True) or {}).get('text','')
    if not isinstance(text,str) or not text.strip():raise ValueError('Enter document text')
    if len(text)>20000:raise ValueError('Text is limited to 20000 characters')
    probs=model.predict_proba(cv.transform([text]))[0]
    return jsonify({'prediction':model.classes_[probs.argmax()],
        'probabilities':dict(zip(model.classes_.tolist(),probs.tolist()))})

@app.get('/api/graph')
def graph():return jsonify(build_graph(engine))

@app.errorhandler(ValueError)
def invalid(exc):return jsonify(error=str(exc)),400

if __name__=='__main__':app.run(host='127.0.0.1',port=8765,debug=False)
