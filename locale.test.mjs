import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import {chapters as ko} from './stories.js';
import {chapters as en} from './en/stories.js';

const script=readFileSync(new URL('./locale.js',import.meta.url),'utf8');
function visit(path,zone,language='ko-KR',saved,blocked=false){
  let href='https://moon.noleunja.com'+path;
  for(let n=0;n<3;n++){
    const location={href,replace:value=>href=value};
    const localStorage=blocked?null:{getItem:()=>saved,setItem:(_,value)=>saved=value};
    const data={URL,location,localStorage,navigator:{language},
      history:{replaceState:(_,__,value)=>{href=value;location.href=value}},
      Intl:{DateTimeFormat:()=>({resolvedOptions:()=>({timeZone:zone})})},
      document:{documentElement:{lang:new URL(href).pathname.match(/^\/(en|es)\//)?.[1] || 'ko'}}};
    vm.runInNewContext(script,data);
    if(href===location.href)return [new URL(href).pathname+new URL(href).search,saved];
  }
  assert.fail('redirect loop');
}
test('regional defaults use Seoul first and browser language when zone is unavailable',()=>{
  assert.equal(visit('/','Asia/Seoul','en-US')[0],'/');
  for(const zone of ['Asia/Tokyo','America/New_York','Europe/London','Australia/Sydney'])assert.equal(visit('/',zone)[0],'/en/');
  assert.equal(visit('/','UTC','ko-KR')[0],'/');
  assert.equal(visit('/',undefined,'fr-FR')[0],'/en/');
  assert.equal(visit('/?ref=test','Europe/Paris')[0],'/en/?ref=test');
});
test('manual preferences, direct English links, disabled storage and invalid values',()=>{
  assert.deepEqual(visit('/en/?lang=en','Asia/Seoul','ko-KR','ko'),['/en/','en']);
  assert.deepEqual(visit('/?lang=ko','Asia/Tokyo','ja','en'),['/','ko']);
  assert.equal(visit('/','Asia/Seoul','ko','en')[0],'/en/');
  assert.equal(visit('/','Europe/Paris','fr','ko')[0],'/');
  assert.equal(visit('/en/','Asia/Seoul','ko','ko')[0],'/en/');
  assert.equal(visit('/ko/','Asia/Tokyo','en','en')[0],'/ko/');
  assert.equal(visit('/?lang=ko','Asia/Tokyo','en',undefined,true)[0],'/?lang=ko');
  assert.equal(visit('/?lang=en','Asia/Seoul','ko',undefined,true)[0],'/en/');
  assert.equal(visit('/?lang=unknown','America/Los_Angeles','ko','xx')[0],'/en/');
});
test('English and Korean stories have matching fields and omit source notes',()=>{
  assert.equal(en.length,ko.length);
  for(const [i,unit] of en.entries()){
    assert.deepEqual(Object.keys(unit).sort(),Object.keys(ko[i]).sort());
    assert.ok(!('source' in unit || 'tradition' in unit));
    assert.equal(unit.axes.length,2);
    unit.axes.forEach(axis=>assert.equal(axis.length,4));
    assert.equal(unit.titles.length,9);
    assert.equal(unit.lines.length,9);
    assert.doesNotMatch(JSON.stringify(unit),/[가-힣]/);
  }
  for(const k of ['titles','lines'])assert.equal(new Set(en.flatMap(c=>c[k])).size,54);
});

test('Spanish language preference and stable links',()=>{
  assert.equal(visit('/','America/Mexico_City','es-MX')[0],'/es/');
  assert.equal(visit('/es/','Asia/Seoul','ko','ko')[0],'/es/');
  assert.equal(visit('/en/','Europe/Madrid','es','es')[0],'/en/');
  assert.deepEqual(visit('/?lang=es','Asia/Seoul'),['/es/','es']);
});
