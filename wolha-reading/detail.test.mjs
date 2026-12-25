import test from 'node:test';
import assert from 'node:assert/strict';
import {chapters as ko} from '../stories.js?v=9';
import {chapters as en} from '../en/stories.js?v=9';
import {chapters as es} from '../es/stories.js?v=11';
import {display} from './detail.js';

function mockDocument(){
  const nodes={};
  function createElement(tag){
    return {tag,children:[],append(...items){this.children.push(...items)},
      insertBefore(item,next){this.children.splice(this.children.indexOf(next),0,item)},
      replaceChildren(){this.children=[]},setAttribute(k,v){this[k]=v}};
  }
  const find=id=>nodes[id]??=createElement(id);
  return {createElement,getElementById:find,querySelector:find,documentElement:{},head:createElement('head')};
}

function check(english,chapters,positions,legacy=false){
  const titles=positions.map(([group,i])=>chapters[group][legacy?'legacyTitles':'titles'][i]);
  const doc=globalThis.document=mockDocument();
  globalThis.location={hostname:'moon.noleunja.com'};
  display({english,spanish:chapters===es,titles});
  assert.equal(doc.head.children.length,1);
  assert.match(doc.head.children[0].src,/adsbygoogle/);
  const [, ...sections]=doc.getElementById('chapters').children;
  const overall=positions.find(([group])=>group===0);
  const [overview]=sections.splice(overall?1:0,1);
  assert.equal(overview.id,'overview');
  const articles=sections;
  assert.equal(articles.length,titles.length);
  assert.equal(overview.children[2].children.length,titles.length);
  assert.doesNotMatch(JSON.stringify(articles),/undefined|월하관상|Wolha/);
  const ordered=overall?[overall,...positions.filter(pair=>pair!==overall)]:positions;
  for(const [k,[group,i]] of ordered.entries()){
    const c=chapters[group];
    const [,title,feature,body,example,warning,up]=articles[k].children;
    assert.equal(title.textContent,c.titles[i]);
    assert.equal(feature.textContent,c.features[0][Math.floor(i/3)]+' '+c.features[1][i%3]);
    assert.equal(body.textContent,c.lines[i]);
    assert.equal(example.textContent,c.examples[i]);
    assert.equal(warning.children[1].textContent,c.cautions[i]);
    assert.equal(up.href,'#overview');
    assert.ok(up.textContent.endsWith(group===0?'↓':'↑'));
    assert.ok(!articles[k].children.some(el=>el.tag==='details'));
    assert.equal(overview.children[2].children[k].href,'#'+articles[k].id);
  }
  return overview.children[1].textContent;
}
test('all 54 stories in both languages, old titles and all lead positions',()=>{
  for(const chapters of [ko,en]){
    for(const field of ['examples','cautions','titles','lines']){
      const values=chapters.flatMap(c=>c[field]);
      assert.equal(new Set(values).size,54);
      assert.ok(values.every(v=>v.length>10));
    }
    for(let k=0;k<6;k++)for(let i=0;i<9;i++){
      const positions=chapters.map((_,j)=>[(k+j)%6,i]);
      const summary=check(chapters===en,chapters,positions);
      assert.ok(summary.length>45);
      assert.equal(check(chapters===en,chapters,positions,true),summary);
    }
  }
});
test('reviewed sample omits eyes and uses the five observed pairs',()=>{
  const summary=check(false,ko,[[1,8],[0,5],[3,0],[4,4],[5,8]],true);
  assert.match(summary,/오랜 친구/);
  assert.match(summary,/기술/);
  assert.doesNotMatch(summary,/눈꼬리|터전운/);
  check(true,en,[[3,4],[4,0],[0,3]]);
  check(true,en,[[3,4],[4,0],[5,3]]);
});
test('direct access and invalid selections do not trigger ads',()=>{
  globalThis.document=mockDocument();
  for(const titles of [[],[ko[0].titles[0],ko[0].titles[1],ko[1].titles[2]],['x','y','z']])display({english:false,titles});
  assert.equal(document.head.children.length,0);
});

test('Spanish readings keep all 54 stories, summaries and home links in Spanish',()=>{
  for(let i=0;i<9;i++){
    const summary=check(false,es,es.map((_,group)=>[group,i]));
    assert.ok(summary.startsWith(es[0].lines[i]));
    assert.equal(document.documentElement.lang,'es');
    assert.equal(document.getElementById('home').href,'/es/');
  }
});
