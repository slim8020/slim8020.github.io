// Run with Node 22+ using node --test reading.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import {interpret,bands} from './reading.js';
import {chapters} from './stories.js?v=8';

// Synthetic frontal geometry. Only points read by the implementation need placement.
function fixture(ratios=bands.map(([l,h])=>(l+h)/2)){
  const points=Array.from({length:478},()=>({x:.5,y:.5}));
  const set=(i,x,y)=>{points[i]={x:.5+x/1000,y:.5+y/1000}};
  const pair=(a,b,width,y)=>{set(a,-width/2,y);set(b,width/2,y)};
  const [length,jaw,brow,bow,spacing,degrees,nose,noseLength,forehead,gap,mouth,lip]=ratios;
  const W=400,H=W*length,E=76,G=spacing*E,N=nose*G,M=mouth*N;
  const a=degrees*Math.PI/180;
  pair(234,454,W,0);pair(172,397,jaw*W,155);set(10,0,-H/2);set(152,0,H/2);
  pair(133,362,G,-70);pair(33,263,G+2*E*Math.cos(a),-70-E*Math.sin(a));
  pair(159,386,G+E,-85);pair(145,374,G+E,-60);
  pair(107,336,gap*G,-125);pair(70,300,gap*G+2*brow*E,-125);
  pair(105,334,gap*G+brow*E,-125-bow*brow*E);pair(55,285,gap*G,-117);
  pair(54,284,forehead*W,-195);set(1,0,24);set(168,0,-95);set(2,0,-95+H*noseLength);
  pair(98,327,N,50);pair(61,291,M,110);set(0,0,110-lip*M/2);
  set(13,0,110);set(14,0,110);set(17,0,110+lip*M/2);
  return {faceLandmarks:[points]};
}
const read=(a,b=a)=>interpret(a,b,1000,1000);
test('54 unique stories and titles, reachable for the specified band pairs',()=>{
  for(const key of ['lines','titles'])assert.equal(new Set(chapters.flatMap(c=>c[key])).size,54);
  for(const [j,c] of chapters.entries()){
    for(let option=0;option<9;option++){
      const r=bands.map(([lo,hi])=>(lo+hi)/2);
      for(const [k,choice] of [Math.floor(option/3),option%3].entries()){
        const i=2*j+k,[lo,hi]=bands[i];
        r[i]+=(choice===1 ? .15 : (choice-1)*.95)*(hi-lo);
      }
      const out=read(fixture(r));
      assert.equal(out.count,6);
      assert.equal(out.title,c.titles[option]);
      assert.equal(out.hint,c.lines[option]);
      assert.equal(out.items[0].example,c.examples[option]);
      assert.equal(out.items[0].caution,c.cautions[option]);
    }
  }
});
test('identical, mirrored, uniformly scaled and rotated images yield the same stories',()=>{
  const a=fixture(), base=read(a);
  assert.deepEqual(read(a),base);
  for(const scale of [.7,1,1.2]){
    const b=structuredClone(a);
    for(const p of b.faceLandmarks[0]){
      const x=p.x-.5,y=p.y-.5;
      p.x=.5-scale*(.8*x-.6*y);p.y=.5+scale*(.6*x+.8*y);
    }
    assert.deepEqual(read(b).items.map(i=>i.body),base.items.map(i=>i.body));
  }
});
test('empty, multiple, clipped, too small, oblique or corrupt faces give no reading',()=>{
  const a=fixture(), pts=a.faceLandmarks[0];
  for(const faceLandmarks of [[],[pts,pts],[[]]]){
    assert.ok(read({faceLandmarks}).error);
  }
  for(const [index,x] of [[10,0],[1,.75],[454,.14],[33,NaN]]){
    const b=fixture();b.faceLandmarks[0][index].x=x;assert.ok(read(a,b).error);
  }
  for(const i of [8,9]){
    const data=Array(16).fill(0);data[10]=.85;data[i]=.5;
    assert.ok(read({...a,facialTransformationMatrixes:[{data}]}).error);
  }
});
test('mask only unstable or expression-affected readings; abstain with fewer than 3 left',()=>{
  const a=fixture(),b=fixture();b.faceLandmarks[0][172].x+=.03;
  const partial=read(a,b);
  assert.equal(partial.count,5);
  assert.equal(partial.items.find(x=>x.reason).name,'총운');
  assert.deepEqual(read(a,b),read(b,a));
  const expr=(...names)=>({...fixture(),faceBlendshapes:[{categories:names.map(categoryName=>({categoryName,score:.9}))}]});
  for(const [name,count] of [['mouthSmileLeft',5],['eyeBlinkRight',5],['browInnerUp',5],['browDownRight',4],['jawOpen',4]]){
    assert.equal(read(a,expr(name)).count,count);
  }
  assert.ok(read(expr('mouthPucker','eyeBlinkLeft','browDownRight')).error);
});
test('mouth changes do not drive work reading',()=>{
  const a=fixture(),b=fixture();b.faceLandmarks[0][61].x+=.03;
  const story=(f,name)=>read(f).items.find(i=>i.name===name).body;
  assert.equal(story(a,'직업운'),story(b,'직업운'));
  assert.notEqual(story(a,'소통운'),story(b,'소통운'));
});
test('nine jaw and brow variants with the same four legacy ratios yield nine readings',()=>{
  const previous=new Set(), current=new Set();
  for(const jaw of [.72,.77,.82])for(const bow of [.06,.10,.14]){
    const r=bands.map(([lo,hi])=>(lo+hi)/2);
    r[1]=jaw;r[3]=bow;
    const f=fixture(r),p=f.faceLandmarks[0];
    const d=(i,j)=>Math.hypot(p[i].x-p[j].x,p[i].y-p[j].y);
    const w=d(234,454);
    previous.add([d(10,152)/w,2*d(133,362)/(d(33,133)+d(362,263)),d(98,327)/w,d(61,291)/w].join(','));
    current.add(read(f).items.map(item=>item.body).sort().join('|'));
  }
  assert.equal(previous.size,1);
  assert.equal(current.size,9);
});
