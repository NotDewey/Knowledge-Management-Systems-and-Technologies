"""Behavioral regression tests for retrieval, grounding, labels and Flask inputs."""
import json,tempfile,unittest
from pathlib import Path
from recommender import Recommender,load_corpus,ROOT
from chatbot import answer
from classifier import evaluate_classifier
from app import app

class SystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.e=Recommender();cls.client=app.test_client()
    def test_seed_exclusion_and_top_five(self):
        hits=self.e.recommend(doc_id='DOC002')
        self.assertEqual(len(hits),5);self.assertNotIn('DOC002',[d['id'] for d in hits])
        self.assertEqual(len({d['id'] for d in hits}),5)
        self.assertEqual([d['score'] for d in hits],sorted([d['score'] for d in hits],reverse=True))
    def test_invalid_inputs(self):
        for args in [{'doc_id':'BAD'},{'query':' '},{},{'doc_id':'DOC001','query':'vpn'}]:
            with self.assertRaises(ValueError):self.e.recommend(**args)
    def test_missing_corpus(self):
        with self.assertRaises(FileNotFoundError):load_corpus(ROOT/'missing.csv')
    def test_duplicate_identifiers(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'corpus.csv';p.write_text('id,title,text\n'+('X,title,words for testing\n'*6))
            with self.assertRaisesRegex(ValueError,'Duplicate'):load_corpus(p)
    def test_out_of_vocabulary_query(self):
        hits=self.e.recommend(query='zzzzxyz qqqqqxyz')
        self.assertTrue(all(d['score']==0 for d in hits))
    def test_chat_abstention(self):
        self.assertTrue(answer(self.e,'What is the weather on Jupiter tomorrow?')['abstained'])
    def test_chat_citations_and_grounding(self):
        response=answer(self.e,'What is DOC006 about?')
        self.assertIn('[DOC006]',response['answer'])
        quoted=response['answer'].split('[DOC006] ')[1]
        self.assertIn(quoted,self.e.docs[self.e.by_id['DOC006']]['text'])
    def test_chat_related_documents(self):
        response=answer(self.e,'What documents are related to DOC002?')
        self.assertEqual(len(response['sources']),5)
        self.assertNotIn('DOC002',[d['id'] for d in response['sources']])
    def test_validation_matches_actual_output(self):
        e=json.loads((ROOT/'evidencias/activity4/evaluation.json').read_text())
        actual={d['id'] for d in self.e.recommend(query=e['query'])}
        for row in e['rows']:self.assertEqual(row['retrieved'],int(row['id'] in actual))
        self.assertEqual(len(e['rows']),30)
    def test_classifier_no_holdout_overlap(self):
        c=evaluate_classifier(self.e.docs)
        self.assertFalse(set(c['train_ids'])&set(c['test_ids']))
        self.assertEqual(len(c['train_ids'])+len(c['test_ids']),30)
    def test_flask_endpoints(self):
        with self.client.get('/') as response:self.assertEqual(response.status_code,200)
        self.assertEqual(len(self.client.post('/api/recommend',json={'id':'DOC002'}).json),5)
        self.assertEqual(self.client.post('/api/chat',json={'question':''}).status_code,400)
        self.assertEqual(self.client.post('/api/classify',json={'text':''}).status_code,400)
        self.assertIn('prediction',self.client.post('/api/classify',json={'text':'An incident caused an outage.'}).json)
        self.assertGreater(len(self.client.get('/api/graph').json['nodes']),30)

if __name__=='__main__':unittest.main(verbosity=2)
