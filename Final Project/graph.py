"""Knowledge graph: explicit relationships and clearly labeled similarity links."""
import networkx as nx

def build_graph(engine):
    g=nx.Graph()
    for d in engine.docs:
        g.add_node(d['id'],label=d['title'],kind='document')
        category='category:'+d['category']
        g.add_node(category,label=d['category'],kind='category')
        g.add_edge(d['id'],category,relation='belongs_to')
        for concept in d['concepts'].split(','):
            node='concept:'+concept
            g.add_node(node,label=concept,kind='concept')
            g.add_edge(d['id'],node,relation='mentions')
    for a,b in [('Identity','Authentication'),('Backup','Recovery'),('Change','Rollback'),
                ('Phishing','Containment'),('Onboarding','Identity'),('SLA','Escalation')]:
        g.add_edge('concept:'+a,'concept:'+b,relation='related_concept')
    for d in engine.docs:
        for hit in engine.recommend(doc_id=d['id'],k=2):
            if hit['score']>=.10:g.add_edge(d['id'],hit['id'],relation='lexically_similar',weight=hit['score'])
    return {'nodes':[dict(id=n,**a) for n,a in g.nodes(data=True)],
            'edges':[dict(source=a,target=b,**v) for a,b,v in g.edges(data=True)]}
