import {chapters as ko} from '../stories.js';
import {chapters as en} from '../en/stories.js';

function readOnce(){
  try{
    const raw=sessionStorage.getItem('wolha.preview');
    sessionStorage.removeItem('wolha.preview');
    return JSON.parse(raw);
  }catch{return null}
}
function display(data){
  if(!data || !Array.isArray(data.titles) || data.titles.length<3 || data.titles.length>6)return;
  const {english,titles}=data;
  const chapters=english?en:ko;
  const chosen=titles.map(title=>chapters.find(ch=>ch.titles.includes(title)));
  if(chosen.includes(undefined)||new Set(chosen).size!==titles.length)return;
  document.documentElement.lang=english?'en':'ko';
  document.title=english?'Wolha · Full reading':'월하관상 · 나의 상세 풀이';
  document.querySelector('h1').textContent=document.title;
  const holder=document.getElementById('chapters');
  holder.replaceChildren();
  chosen.forEach((chapter,i)=>{
    const section=document.createElement('article');
    const title=titles[i];
    for(const [tag,text] of [['small',chapter.name+' · '+chapter.area],['h2',title],['p',chapter.lines[chapter.titles.indexOf(title)]],['p',chapter.tradition],['small',chapter.source]]){
      const child=document.createElement(tag);
      child.textContent=text;
      section.append(child);
    }
    holder.append(section);
  });
  document.getElementById('note').textContent=english?'For entertainment only. Close this tab to see the measurements or share your story.':'재미로 보는 창작 풀이예요. 이 탭을 닫으면 원래 화면에서 측정값을 확인하거나 대표 풀이를 공유할 수 있어요.';
  const home=document.querySelector('.folio a');
  home.textContent=english?'Wolha home':'월하관상 홈';
  home.href=english?'/en/':'/ko/';
  if(location.hostname!=='moon.noleunja.com')return;
  // Google controls the reward, dismissal and no-fill behavior on this URL.
  const script=document.createElement('script');
  script.async=true;
  script.crossOrigin='anonymous';
  script.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1699435265696975';
  document.head.append(script);
}
display(readOnce());
