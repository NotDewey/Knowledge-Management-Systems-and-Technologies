import fs from 'node:fs';
import assert from 'node:assert/strict';
const M=JSON.parse(fs.readFileSync(new URL('./site/dist/model.json',import.meta.url),'utf8'));
const source=fs.readFileSync(new URL('./site/dist/app.js',import.meta.url),'utf8');
const computational=source.slice(source.indexOf('function normalize'),source.indexOf('function renderLibrary'));
const api=new Function('M',computational+'; return {recommend,answer,classify};')(M);
for(const test of M.recommendations){
 const actual=api.recommend(test.doc_id?{id:test.doc_id}:{query:test.query});
 assert.deepEqual(actual.map(d=>d.id),test.results.map(d=>d.id));
 actual.forEach((d,i)=>assert.ok(Math.abs(d.score-test.results[i].score)<1e-12));
 console.log('PASS recommendation parity:',test.name);
}
for(const test of M.chat_tests){const actual=api.answer(test.question);assert.equal(actual.answer,test.answer);assert.equal(actual.abstained,test.abstained);console.log('PASS chatbot parity:',test.type);}
const actual=api.recommend({query:M.evaluation.query});assert.deepEqual(actual.map(d=>d.id),M.evaluation.retrieved.map(d=>d.id));
const result=api.classify('An employee reported a failed connection. The analyst resolved the incident.');
assert.ok(Math.abs(result.reduce((a,b)=>a+b.probability,0)-1)<1e-12);
console.log('PASS evaluation rank parity and classifier probability normalization');
