'use strict';
const assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'../../..');global.window=globalThis;require(path.join(root,'assets/js/content.js'));require(path.join(root,'assets/js/lessons.js'));
const {defs}=require(path.join(root,'assets/js/foundation-lab.js'));
const old=require(path.join(root,'assets/js/algorithms.js'));
let count=0;const check=(fn)=>{fn();count++;};
for(const l of SatrContent.lessons.filter(l=>l.module==='01-asoslar')){
  check(()=>{assert(l.theoryWords>=1500&&l.theoryWords<=2500);assert(l.words>=1500&&l.words<=2500);assert.equal(l.questions.length,10);assert.equal(l.snippets.length,2);assert(l.html.includes('<details>'));assert(l.html.match(/<table>/g).length>=2);assert(l.toc.length>=10);if(l.visualizer)assert(Object.hasOwn(old.defs,l.visualizer));});
  check(()=>{const answers=Object.fromEntries(l.questions.map(q=>[q.id,q.correct]));assert.equal(SatrLessons.score(l.questions,answers),10);assert.equal(SatrLessons.score(l.questions,{}),0);for(const q of l.questions){const x=answers[q.id];answers[q.id]=(x+1)%4;assert.equal(SatrLessons.score(l.questions,answers),9);answers[q.id]=x;}});
  check(()=>{const q=l.questions[0],r=SatrLessons.clean({[l.id]:{answers:{[q.id]:q.correct,'bad':3},best:-1,status:'invalid',notes:'x',history:[{from:'todo',to:'done',at:'2026-12-03T00:00:00Z'},{from:'x',to:'done',at:'bad'}],revisitAt:'bad'}})[l.id];assert.equal(r.best,1);assert.deepEqual(r.answers,{[q.id]:q.correct});assert.equal(r.status,'todo');assert.equal(r.history.length,1);assert.equal(r.revisitAt,'');});
  check(()=>{for(const p of l.snippets){assert(p.languages.python.source.includes('def solve'));assert(p.languages.java.source.includes('public static void main'));assert(p.javaCoreHtml.includes('highlight'));assert(p.languages.python.html.includes('highlight'));}});
  check(()=>{const d=defs[l.id],v=Object.fromEntries(d.fields.map(([k,_,s])=>[k,s]));const a=d.run(v);assert(a.columns.length>0);assert(a.rows.every(row=>row.length===a.columns.length));assert(typeof a.result==='string');});
}
check(()=>{assert.deepEqual(SatrLessons.shuffle([0,1,2,3],()=>0),[1,2,3,0]);assert.deepEqual(SatrLessons.shuffle([0,1,2,3],()=>0.999),[0,1,2,3]);});
check(()=>assert.deepEqual(SatrLessons.clean(null),{}));
let seed=20261203;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n;};const str=(n,alphabet='abc')=>Array.from({length:n},()=>alphabet[rnd(alphabet.length)]).join('');
for(let t=0;t<100;t++){
 const s=str(rnd(12));const l=rnd(s.length+1),r=l+rnd(s.length-l+1),p=str(1+rnd(6));
 check(()=>assert.equal(defs.strings.run({s,l:String(l),r:String(r)}).result,s.slice(0,l)+s.slice(l,r).split('').reverse().join('')+s.slice(r)));
 check(()=>{let best=0;for(let i=0;i<s.length;i++)for(let j=i+1;j<=s.length;j++)if(new Set(s.slice(i,j)).size===j-i)best=Math.max(best,j-i);assert.equal(defs.window.run({s}).result,`Eng uzun uzunlik: ${best}`);});
 check(()=>{const matches=[];for(let i=0;i+p.length<=s.length;i++)if([...s.slice(i,i+p.length)].sort().join('')===[...p].sort().join(''))matches.push(i);assert.equal(defs.anagram.run({s,p}).result,`${matches.length} ta moslik; indekslar: [${matches.join(', ')}]`);});
 check(()=>{const s=str(rnd(16),'()[]{}');let b=s;for(;;){const n=b.replace(/\(\)|\[\]|\{\}/g,'');if(n===b)break;b=n;}assert.equal(defs.brackets.run({s}).result,b?'NO':'YES');});
 check(()=>{const s=str(rnd(10),'aé😀中');const a=defs.encoding.run({s});assert.equal(a.rows.length,[...s].length);assert.equal(a.result,`${[...s].length} kod nuqtasi · ${Buffer.byteLength(s)} bayt · ${s.length} UTF-16 birligi`);});
 check(()=>{const words=Array.from({length:1+rnd(8)},()=>str(rnd(7)));let max=0;for(let i=0;i<words.length;i++)for(let j=i+1;j<words.length;j++)for(let k=1;k<=Math.min(words[i].length,words[j].length);k++)if(words[i].slice(0,k)===words[j].slice(0,k))max=Math.max(max,k);assert(defs.lexsort.run({s:words.join('\n')}).result.startsWith(`Maksimal LCP: ${max};`));});
 check(()=>{const s=str(rnd(20),'ab \n\t');const a=defs.fastio.run({s});assert.deepEqual(a.rows.map(row=>JSON.parse(row[1])),s.split('\n'));});
}
for(const [id,v] of [['strings',{s:'abc',l:'2',r:'1'}],['window',{s:'A'}],['brackets',{s:'hello'}],['anagram',{s:'abc',p:''}],['lexsort',{s:'ABC'}],['encoding',{s:'a'.repeat(41)}],['fastio',{s:'a'.repeat(301)}]])check(()=>assert.throws(()=>defs[id].run(v)));
console.log('PASS:',count,'kontent, quiz va laboratoriya tekshiruvi (700 tasodifiy lab sinovi)');
