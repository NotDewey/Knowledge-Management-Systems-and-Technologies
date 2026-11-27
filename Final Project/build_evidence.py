"""Execute real tests, freeze browser model, and export traceable evidence."""
import csv,hashlib,importlib.metadata,json,platform
from pathlib import Path
from recommender import ROOT,Recommender,STOPWORDS
from chatbot import answer
from classifier import evaluate_classifier,fit_classifier
from graph import build_graph
from evaluate import run_evaluation

TESTS=[
 {'name':'Policy/Process seed','doc_id':'DOC002','comment':'The seed concerns VPN recovery. Related access policy, incident and FAQ share the same recovery task. Training and onboarding are broader lexical neighbors and require a relevance check.'},
 {'name':'Support/Incidents seed','doc_id':'DOC008','comment':'A failed backup should retrieve retention and restoration material. A shared term alone does not guarantee an actionable recovery instruction.'},
 {'name':'Free-text query','query':'restore deleted customer files after a failed backup','comment':'The query joins deletion, customer files and a failed backup. Inspect the restore procedure and FAQ before applying a recovery point.'},
]
CHAT_TESTS=[
 ('General information','What is DOC006 about?','The answer should describe the backup policy and cite DOC006.'),
 ('Recommendation','What documents are related to DOC002?','The answer should list five distinct related documents, excluding DOC002, with similarity scores.'),
 ('Free-form interpretation','How do I restore deleted customer files after a failed backup?','The retrieved evidence should mention owner approval, an earlier successful recovery point and validation.'),
 ('Out-of-domain control','What is the weather on Jupiter tomorrow?','The system should abstain because the corpus contains no relevant evidence.'),
]

def sparse_rows(matrix):
    return [{str(i):float(v) for i,v in zip(row.indices,row.data)} for row in matrix.tocsr()]

def main():
    e=Recommender();out=ROOT/'evidencias';out.mkdir(exist_ok=True)
    recommendations=[]
    for n,test in enumerate(TESTS,1):
        results=e.recommend(doc_id=test.get('doc_id'),query=test.get('query'))
        entry=dict(test,results=results);recommendations.append(entry)
        folder=out/'activity3';folder.mkdir(exist_ok=True)
        log=f"TEST {n}: {test['name']}\nINPUT: {test.get('doc_id',test.get('query'))}\n\n"+'\n'.join(f"{rank}. {d['id']} cosine={d['score']:.6f} {d['title']}" for rank,d in enumerate(results,1))+'\n\nINTERPRETATION: '+test['comment']
        (folder/f'test{n}.log').write_text(log,encoding='utf-8')
    evaluation=run_evaluation(e,out/'activity4')
    chats=[]
    for kind,q,note in CHAT_TESTS:
        result=answer(e,q);chats.append(dict(type=kind,question=q,expected=note,**result))
    (out/'chat_tests.json').write_text(json.dumps(chats,indent=2),encoding='utf-8')
    classification=evaluate_classifier(e.docs)
    (out/'classification.json').write_text(json.dumps(classification,indent=2),encoding='utf-8')
    graph=build_graph(e)
    (out/'graph.json').write_text(json.dumps(graph,indent=2),encoding='utf-8')
    cv,model=fit_classifier(e.docs)
    browser=dict(documents=e.docs,stopwords=STOPWORDS,
        vocabulary=e.vectorizer.vocabulary_,idf=e.vectorizer.idf_.tolist(),vectors=sparse_rows(e.matrix),
        classifier=dict(vocabulary=cv.vocabulary_,idf=cv.idf_.tolist(),classes=model.classes_.tolist(),
            coefficients=model.coef_.tolist(),intercept=model.intercept_.tolist()),
        evaluation=evaluation,classification=classification,graph=graph,
        recommendations=recommendations,chat_tests=chats)
    # Vocabulary indices can be NumPy scalar integers.
    payload=json.dumps(browser,default=lambda o:int(o),separators=(',',':'))
    site=ROOT/'site'/'dist';site.mkdir(parents=True,exist_ok=True)
    (site/'model.json').write_text(payload,encoding='utf-8')
    summary=dict(corpus_sha256=hashlib.sha256((ROOT/'corpus.csv').read_bytes()).hexdigest(),
        document_count=len(e.docs),vocabulary_size=len(e.vectorizer.vocabulary_),
        retrieval=evaluation['metrics'],counts=evaluation['counts'],
        classification=classification['report'],graph_nodes=len(graph['nodes']),graph_edges=len(graph['edges']),
        environment=dict(python=platform.python_version(),**{x:importlib.metadata.version(x) for x in ['scikit-learn','numpy','matplotlib','networkx','Flask']}))
    (out/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
