'use strict';
// Integratsion invariantlar: barcha darslar, kodlar, quiz va laboratoriya identifikatorlari.
const fs=require('node:fs'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'../../..');global.window=globalThis;
require(path.join(root,'assets/js/content.js')); global.SatrFoundationLab=require(path.join(root,'assets/js/foundation-lab.js')); for(const n of ['matching','palindrome','automata','suffix','combinatorics','dp','structures'])require(path.join(root,'assets/js/'+n+'-lab.js'));
global.SatrAlgorithms=require(path.join(root,'assets/js/algorithms.js'));for(const n of ['lessons','bank','workspace'])require(path.join(root,'assets/js/'+n+'.js'));
const c=SatrContent;const catalog=new Map(['catalog.json','catalog-qoshimcha.json'].flatMap(n=>JSON.parse(fs.readFileSync(path.join(root,'manba',n),'utf8'))).map(p=>[p.id,p]));
assert.equal(c.lessons.length,45);assert.equal(c.curriculum.modules.length,8);assert.equal(c.problems.length,481);assert.equal(c.glossary.length,153);assert.equal(catalog.size,90);assert.equal(Object.keys(SatrAlgorithms.defs).length,20);assert.equal(Object.keys(SatrFoundationLab.defs).length,45);
const seen=new Set(),quizIds=new Set();let quiz=0,answers=0,snippets=0,relations=0;
for(const l of c.lessons){assert(l.theoryWords>=1500&&l.theoryWords<=2500);assert(l.words>=1500&&l.words<=2500);assert.equal(l.questions.length,10);assert.equal(l.snippets.length,2);assert(SatrFoundationLab.defs[l.id]);if(l.visualizer)assert(SatrAlgorithms.defs[l.visualizer]);assert(l.problemIds.length>=10&&l.problemIds.length<=20);relations+=l.problemIds.length;assert.equal(new Set(l.problemIds).size,l.problemIds.length);for(const id of l.problemIds)assert(c.problems.some(p=>p.id===id&&p.lessonIds.includes(l.id)));
 for(const q of l.questions){quiz++;assert(!quizIds.has(l.id+'/'+q.id));quizIds.add(l.id+'/'+q.id);assert.equal(q.options.length,4);assert.equal(new Set(q.options).size,4);assert(q.explanation.trim());for(let i=0;i<4;i++){assert.equal(SatrLessons.score(l.questions,{[q.id]:i}),Number(i===q.correct));answers++;}}
 for(const p of l.snippets){assert(catalog.has(p.id));seen.add(p.id);for(const lang of ['java','python']){assert.equal(p.languages[lang].source,fs.readFileSync(path.join(root,'manba',catalog.get(p.id)[lang]),'utf8'));snippets++;}}
}
assert.equal(seen.size,90);assert.equal(quiz,450);assert.equal(snippets,180);assert.equal(answers,1800);assert.equal(relations,680);
assert.equal(new Set(c.problems.map(p=>p.id)).size,481);assert.equal(new Set(c.problems.map(p=>p.url)).size,481);
const report={lessons:c.lessons.length,modules:c.curriculum.modules.length,theoryWords:c.lessons.reduce((a,l)=>a+l.theoryWords,0),quiz,answerScoringChecks:answers,programSources:snippets,distinctPairs:seen.size,problems:c.problems.length,relations,visualizers:Object.keys(SatrAlgorithms.defs).length,labs:Object.keys(SatrFoundationLab.defs).length,search:SatrWorkspace.searchIndex.length};console.log(report);fs.writeFileSync(path.join(__dirname,'catalog-results.json'),JSON.stringify(report,null,2)+'\n');
