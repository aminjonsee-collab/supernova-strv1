'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
global.window=globalThis;
require('../../../assets/js/content.js');require('../../../assets/js/lessons.js');
const shared=require('../../../assets/js/foundation-lab.js');global.SatrFoundationLab=shared;require('../../../assets/js/matching-lab.js');const {defs}=require('../../../assets/js/palindrome-lab.js');const old=require('../../../assets/js/algorithms.js');
const rev=s=>s.split('').reverse().join(''),pal=s=>s===rev(s),range=n=>Array.from({length:n},(_,i)=>i);
const subs=s=>range(s.length).flatMap(l=>range(s.length-l).map(j=>s.slice(l,l+j+1)));
let seed=43026;const rand=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n);};const word=n=>range(n).map(()=> 'abc'[rand(3)]).join('');
const counts=Object.fromEntries(Object.keys(defs).map(id=>[id,0]));let content=0,quiz=0;
const moduleLessons=SatrContent.lessons.filter(l=>l.module==='03-palindromlar');assert.equal(moduleLessons.length,5);assert(SatrContent.lessons.length>=24);
for(const l of moduleLessons){assert(l.theoryWords>=1500&&l.words<=2500);assert.equal(l.questions.length,10);assert.equal(l.snippets.length,2);assert(l.html.includes('<details>'));assert(l.html.match(/<table>/g).length>=2);if(l.visualizer)assert(Object.hasOwn(old.defs,l.visualizer));assert.equal(shared.defs[l.id],defs[l.id]);const answers=Object.fromEntries(l.questions.map(q=>[q.id,q.correct]));assert.equal(SatrLessons.score(l.questions,answers),10);assert.equal(SatrLessons.score(l.questions,{}),0);for(const q of l.questions){assert(q.explanation&&new Set(q.options).size===4);assert.equal(SatrLessons.score(l.questions,{...answers,[q.id]:(q.correct+1)%4}),9);quiz++;}for(const p of l.snippets){assert(p.languages.python.source.includes('def solve'));assert(p.languages.java.source.includes('public static void main'));}const input=Object.fromEntries(defs[l.id].fields.map(([k,_,v])=>[k,v]));assert(defs[l.id].run(input).rows.every(r=>r.length===defs[l.id].run(input).columns.length));content++;}
function check(id,s){const ps=subs(s).filter(pal);let input={s},want;
 if(id==='center'||id==='manacher')want=String(ps.length);
 else if(id==='eertree')want=String(new Set(ps).size);
 else if(id==='pal-dp'){let best=0;for(let mask=0;mask<1<<s.length;mask++){const t=[...s].filter((_,i)=>mask>>i&1).join('');if(pal(t))best=Math.max(best,t.length);}const memo=new Map([[s.length,0]]);function cut(i){if(memo.has(i))return memo.get(i);let ans=Infinity;for(let j=i+1;j<=s.length;j++)if(pal(s.slice(i,j)))ans=Math.min(ans,1+cut(j));memo.set(i,ans);return ans;}want=`LPS: ${best}; minimal bo‘lak: ${cut(0)}`;}
 else if(id==='pal-hash'){const l=rand(s.length+1),r=l+rand(s.length-l+1),b=2+rand(999),m=2+rand(1000000006);input={s,l:String(l),r:String(r),b:String(b),m:String(m)};want=pal(s.slice(l,r))?'YES':'NO';}
 const a=defs[id].run(input);assert.equal(a.result,want,JSON.stringify({id,input}));assert(a.rows.every(r=>r.length===a.columns.length));
 if(id==='manacher'){for(const row of a.rows){const [type,i,,,,k]=row;let radius=0;if(type==='Toq'){for(let j=0;i-j>=0&&i+j<s.length&&pal(s.slice(i-j,i+j+1));j++)radius++;}else{for(let j=1;i-j>=0&&i+j<=s.length&&pal(s.slice(i-j,i+j));j++)radius++;}assert.equal(k,radius,JSON.stringify({s,type,i}));}}
 if(id==='eertree'){const freq=a.rows.filter(r=>r[0]==='—');assert.equal(freq.length,new Set(ps).size);for(const row of freq)assert.equal(row[6],ps.filter(p=>p===row[4]).length);}
 if(id==='pal-hash'){const {l,r,b,m}=input;const hash=t=>Number([...t].reduce((h,c)=>(h*BigInt(b)+BigInt(c.charCodeAt(0)-96))%BigInt(m),0n));const row=a.rows.at(-1);assert.equal(row[1],hash(s.slice(+l,+r)));assert.equal(row[2],hash(rev(s.slice(+l,+r))));}
}
for(const id of Object.keys(defs)){for(let t=0;t<100;t++){check(id,word(rand(12)));counts[id]++;}console.log(id,counts[id],'PASS');}
let exhaustive=0;for(let n=0;n<=7;n++)for(let mask=0;mask<1<<n;mask++){const s=range(n).map(i=>mask>>i&1?'a':'b').join('');for(const id of Object.keys(defs)){check(id,s);exhaustive++;}}
const collision=defs['pal-hash'].run({s:'ab',l:'0',r:'2',b:'3',m:'2'});assert.equal(collision.result,'NO');assert(collision.rows.at(-1).at(-1).includes('kolliziya'));assert.equal(collision.rows.at(-1)[1],collision.rows.at(-1)[2]);
for(const d of Object.values(defs)){const input=Object.fromEntries(d.fields.map(([k,_,v])=>[k,v]));assert.throws(()=>d.run({...input,s:'A!'}));}
assert.throws(()=>defs['pal-hash'].run({s:'ab',l:'2',r:'1',b:'3',m:'7'}));
const report={seed:43026,random:counts,exhaustive,content,quiz,collision:1,invalid:6};fs.writeFileSync(path.join(__dirname,'lab-results.json'),JSON.stringify(report,null,2));console.log('PASS',JSON.stringify(report));
