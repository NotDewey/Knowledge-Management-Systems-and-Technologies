"""Activity 4: evaluate the unmodified Activity 3 retriever against explicit labels."""
import csv,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.metrics import precision_score,recall_score,f1_score,confusion_matrix,ConfusionMatrixDisplay
from recommender import Recommender,ROOT

QUERY='VPN connection fails after password change'
# Labels derive from the operational need, never from rank or similarity.
# Relevant: a corrective action or applicable policy for this specific failure.
RELEVANT={'DOC001','DOC002','DOC003','DOC004','DOC026'}

def run_evaluation(engine,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    retrieved=engine.recommend(query=QUERY)
    selected={d['id'] for d in retrieved}
    rows=[]
    for d in engine.docs:
        t=int(d['id'] in RELEVANT);p=int(d['id'] in selected)
        result={(1,1):'TP',(0,1):'FP',(1,0):'FN',(0,0):'TN'}[t,p]
        reason=('Contains corrective steps or applicable access policy for stale credentials.' if t else
            'Prevention training without corrective recovery steps.' if d['id']=='DOC005' else
            'Addresses another operational need, not this remote access failure.')
        rows.append(dict(id=d['id'],title=d['title'],ground_truth=t,retrieved=p,outcome=result,reason=reason))
    truth=[r['ground_truth'] for r in rows];pred=[r['retrieved'] for r in rows]
    cm=confusion_matrix(truth,pred,labels=[0,1])
    metrics=dict(precision=float(precision_score(truth,pred,zero_division=0)),
        recall=float(recall_score(truth,pred,zero_division=0)),f1=float(f1_score(truth,pred,zero_division=0)))
    result=dict(query=QUERY,relevant_ids=sorted(RELEVANT),retrieved=retrieved,
        rows=rows,metrics=metrics,matrix=cm.tolist(),
        counts=dict(TN=int(cm[0,0]),FP=int(cm[0,1]),FN=int(cm[1,0]),TP=int(cm[1,1])),
        label_method='Single-author scenario labels defined by operational corrective relevance; no independent adjudication.')
    with (out/'validation.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    (out/'evaluation.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    fig,ax=plt.subplots(figsize=(5.7,4.4));ConfusionMatrixDisplay(cm,display_labels=['Not relevant','Relevant']).plot(ax=ax,cmap='Greys',colorbar=False)
    ax.set_title('Top-5 retrieval: operational relevance');fig.tight_layout();fig.savefig(out/'confusion_matrix.png',dpi=180);plt.close(fig)
    fig,ax=plt.subplots(figsize=(6.2,3.6));bars=ax.bar(['Precision@5','Recall@5','F1@5'],list(metrics.values()),color=['#303030']*3)
    ax.set_ylim(0,1.13);ax.set_ylabel('Score');ax.set_title('One query, 30 labeled documents')
    for bar,value in zip(bars,metrics.values()):ax.text(bar.get_x()+bar.get_width()/2,value+.025,f'{value:.3f}',ha='center')
    fig.tight_layout();fig.savefig(out/'performance.png',dpi=180);plt.close(fig)
    log='QUERY: '+QUERY+'\n\nGROUND TRUTH AND RETRIEVAL\n'+'\n'.join(f"{r['id']} truth={r['ground_truth']} retrieved={r['retrieved']} {r['outcome']}" for r in rows)
    log+='\n\nMETRICS\n'+json.dumps(metrics,indent=2)+'\n\nCONFUSION MATRIX [TN FP; FN TP]\n'+str(cm)
    (out/'execution.log').write_text(log,encoding='utf-8');print(log)
    return result

if __name__=='__main__':run_evaluation(Recommender(),ROOT/'evidencias'/'activity4')
