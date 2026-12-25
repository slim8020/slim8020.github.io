import {chapters as ko} from '../stories.js?v=12';
import {chapters as en} from '../en/stories.js?v=9';
import {chapters as es} from '../es/stories.js?v=11';
import {combine} from './summary.js?v=8';

function readOnce(){
  try{
    const raw=sessionStorage.getItem('wolha.preview');
    sessionStorage.removeItem('wolha.preview');
    return JSON.parse(raw);
  }catch{return null}
}
function node(tag,text,cls){
  const el=document.createElement(tag);
  if(text)el.textContent=text;
  if(cls)el.className=cls;
  return el;
}
export function display(data){
  if(!data || !Array.isArray(data.titles) || data.titles.length<3 || data.titles.length>6)return;
  const {english,spanish,titles}=data;
  const chapters=spanish?es:english?en:ko;
  const chosen=titles.map(title=>{
    const group=chapters.findIndex(c=>c.titles.includes(title)||c.legacyTitles?.includes(title));
    const chapter=chapters[group];
    if(!chapter)return null;
    const index=Math.max(chapter.titles.indexOf(title),chapter.legacyTitles?.indexOf(title) ?? -1);
    return {group,chapter,index};
  });
  if(chosen.includes(null)||new Set(chosen.map(r=>r.group)).size!==titles.length)return;
  const t=(k,e,s)=>spanish?s:english?e:k;
  document.documentElement.lang=spanish?'es':english?'en':'ko';
  document.title=t('나의 상세 풀이','Your full reading', "Tu lectura completa");
  document.querySelector('h1').textContent=document.title;
  const holder=document.getElementById('chapters');
  holder.replaceChildren();
  const overview=node('section',null,'overview');
  overview.id='overview';
  const nav=node('nav');
  nav.setAttribute('aria-label',t('부위별 풀이 바로가기','Jump to a reading', "Ir a un tema"));
  overview.append(node('h2',t('종합 관상 풀이','Your reading at a glance', "Resumen de tu lectura")),node('p',combine(chosen,english || spanish)),nav);
  holder.append(node('p',t('사진 속 얼굴의 특징을 바탕으로 이야기를 만들었어요. 재미로만 즐겨 주세요. 실제 성격이나 미래를 알 수는 없어요.','These stories are for fun. A photo cannot tell your personality or future.', "Estas historias son solo para divertirse. Una foto no revela tu personalidad ni predice el futuro."),'context'),overview);
  const overall=chosen.find(row=>row.group===0);
  const ordered=overall?[overall,...chosen.filter(row=>row!==overall)]:chosen;
  ordered.forEach(({chapter,index,group})=>{
    const section=document.createElement('article');
    section.id='reading-'+group;
    const title=chapter.titles[index];
    const jump=node('a');
    jump.href='#'+section.id;
    jump.append(node('span',chapter.name),title);
    nav.append(jump);
    const [first,second]=chapter.features;
    const feature=first[Math.floor(index/3)]+' '+second[index%3];
    const caution=node('div',null,'caution');
    caution.append(node('h3',t('조심할 점','What to watch for', "Ten en cuenta")),node('p',chapter.cautions[index]));
    const direction=group===0?' ↓':' ↑';
    const up=node('a',t('종합 풀이로','Go to overview', "Volver al resumen")+direction,'up');
    up.href='#overview';
    section.append(node('small',chapter.name),node('h2',title),node('p',feature,'feature'),
      node('p',chapter.lines[index]),node('p',chapter.examples[index]),caution,up);
    if(group===0)holder.insertBefore(section,overview);
    else holder.append(section);
  });
  document.getElementById('note').textContent=t('이 탭을 닫으면 원래 화면에서 대표 풀이를 공유할 수 있어요.','Close this tab to share your story.', "Cierra esta pestaña para compartir tu historia destacada.");
  const home=document.getElementById('home');
  home.textContent=t('처음으로','Home', "Inicio");
  home.href=spanish?'/es/':english?'/en/':'/ko/';
  if(location.hostname!=='moon.noleunja.com')return;
  // Google controls the reward, dismissal and no-fill behavior on this URL.
  const script=document.createElement('script');
  script.async=true;
  script.crossOrigin='anonymous';
  script.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1699435265696975';
  document.head.append(script);
}
if(typeof document!=='undefined')display(readOnce());
