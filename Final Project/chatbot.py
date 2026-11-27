"""Retrieval-grounded extractive chatbot. Deterministic generation, no LLM."""
import re
from recommender import clean,STOPWORDS

def answer(engine,question):
    if not question or not question.strip():raise ValueError('Please enter a question')
    if len(question)>4000:raise ValueError('Question is limited to 4000 characters')
    ids=re.findall(r'\bDOC\d{3}\b',question.upper())
    mode='recommendation' if re.search(r'\b(related|recommend|similar)\b',question,re.I) else 'general'
    if ids and ids[0] not in engine.by_id:raise ValueError(f'Unknown document ID: {ids[0]}')
    if mode=='recommendation':
        hits=engine.recommend(doc_id=ids[0]) if ids else engine.recommend(query=question)
        text='Related documents ranked by TF-IDF cosine similarity:\n'+'\n'.join(
            f"[{d['id']}] {d['title']} (cosine {d['score']:.4f})" for d in hits)
        return {'mode':mode,'answer':text,'sources':hits,'abstained':False}
    if ids:
        doc=engine.docs[engine.by_id[ids[0]]]
        hits=[dict(doc,score=1.0)]
    else:hits=engine.recommend(query=question,k=3)
    if not ids and hits[0]['score']<.10:
        return {'mode':'abstention','answer':'I could not find sufficient evidence in the Nexo corpus. Please rephrase the question or contact the knowledge owner.', 'sources':[], 'abstained':True}
    # Select up to three evidence sentences, prioritizing overlap with the query.
    terms=set(clean(question).split())-set(STOPWORDS)
    pieces=[]
    for d in hits:
        if d['score']<.10:continue
        sentences=re.split(r'(?<=[.!?])\s+',d['text'])
        ranked=sorted(enumerate(sentences),key=lambda x:(-len(terms&set(clean(x[1]).split())),x[0]))
        chosen=sorted(ranked[:2],key=lambda x:x[0])
        pieces.append(f"[{d['id']}] "+' '.join(s for _,s in chosen))
    text='Evidence from the simulated Nexo knowledge base:\n'+'\n\n'.join(pieces)
    return {'mode':'general' if ids else 'free-form','answer':text,'sources':hits,'abstained':False}
