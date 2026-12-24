import {interpret} from './reading.js?v=3';

const $=id=>document.getElementById(id);
const panel=$('panel'), video=document.querySelector('video'), oval=document.querySelector('.oval');
const canvas=document.querySelector('canvas'), file=$('file');
let session=0, loading, stream, mode;
const cdn='https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.22-rc.20250304';
async function loadModel(){
  const {FilesetResolver,FaceLandmarker}=await import(cdn+'/vision_bundle.mjs');
  const vision=await FilesetResolver.forVisionTasks(cdn+'/wasm');
  return FaceLandmarker.createFromOptions(vision,{
    baseOptions:{modelAssetPath:'https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task',delegate:'CPU'},
    runningMode:'IMAGE',numFaces:2,minFaceDetectionConfidence:.55,
    outputFaceBlendshapes:true,outputFacialTransformationMatrixes:true
  });
}

function stop(){
  stream?.getTracks().forEach(t=>t.stop());
  stream=null;
  video.srcObject=null;
}
function clearPhoto(){
  canvas.width=canvas.height=0;
  file.value='';
}
function clean(){
  ++session;
  stop();
  clearPhoto();
  $('story').replaceChildren();
}
function show(state,title,hint='',actions=[]){
  mode=state;
  $('title').textContent=title;
  $('hint').textContent=hint;
  $('frame').hidden=!['camera','check','analyze'].includes(state);
  video.hidden=oval.hidden=state!=='camera';
  canvas.hidden=!['check','analyze'].includes(state);
  $('tips').hidden=state!=='tips';
  $('result').hidden=state!=='result';
  $('busy').hidden=!['waiting','analyze'].includes(state);
  for(const b of $('controls').children)b.hidden=!actions.includes(b.id);
  if(!panel.open)panel.showModal();
  panel.scrollTop=0;
  $('title').focus({preventScroll:true});
}
function failure(message){
  stop();
  clearPhoto();
  show('error','다시 시도해 주세요',message,['again','other']);
}
function exit(){
  if($('sharePanel').open)$('sharePanel').close();
  clean();
  panel.close();
}
$('guide').onclick=()=>show('tips','이용 안내');
$('close').onclick=$('ok').onclick=$('reset').onclick=exit;
panel.oncancel=e=>{e.preventDefault();exit()};
panel.onclick=e=>{if(e.target===panel)exit()};
window.addEventListener('pagehide',exit);
document.addEventListener('visibilitychange',()=>{
  if(document.hidden && (mode==='camera'||stream||mode==='waiting') && panel.open)exit();
});

async function openCamera(){
  clean();
  const current=session;
  if(!navigator.mediaDevices?.getUserMedia)return failure('이 브라우저에서는 카메라를 열 수 없어요. 기본 브라우저로 열거나 사진을 선택해 주세요.');
  show('waiting','카메라 연결 중','브라우저에서 카메라 사용을 허용해 주세요.',['other']);
  try{
    const next=await navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:'user',width:{ideal:1280},height:{ideal:960}}});
    if(session!==current){next.getTracks().forEach(t=>t.stop());return}
    stream=next;
    stream.getVideoTracks()[0].onended=()=>{if(current===session)failure('카메라 연결이 끊어졌어요. 다시 연결하거나 사진을 선택해 주세요.')};
    video.srcObject=stream;
    $('shoot').disabled=true;
    show('camera','얼굴을 맞춰 주세요','카메라를 팔 길이만큼 떨어뜨리고 입을 편히 다문 채 정면을 봐 주세요.',['shoot','other']);
    await video.play();
    if(current===session)$('shoot').disabled=false;
  }catch(e){
    if(session!==current)return;
    const errors={
      NotAllowedError:'카메라 접근이 차단됐어요. 주소창의 사이트 설정에서 카메라를 허용하거나 사진을 선택해 주세요.',
      NotFoundError:'연결된 카메라가 없어요. 카메라를 연결하거나 사진을 선택해 주세요.',
      NotReadableError:'다른 앱이 카메라를 사용 중일 수 있어요. 그 앱을 닫거나 사진을 선택해 주세요.'
    };
    failure(errors[e.name]||'카메라를 켤 수 없어요. 다른 브라우저로 열거나 사진을 선택해 주세요.');
  }
}
$('open').onclick=$('again').onclick=openCamera;
function preview(source,w,h,mirror){
  if(!w||!h)throw Error();
  let sw=w,sh=h;
  if(mirror){
    const ratio=video.clientWidth/video.clientHeight;
    sw=Math.min(w,h*ratio);
    sh=Math.min(h,w/ratio);
  }
  const scale=Math.min(1,1280/Math.max(sw,sh));
  canvas.width=Math.round(sw*scale);
  canvas.height=Math.round(sh*scale);
  const ctx=canvas.getContext('2d');
  if(mirror){ctx.translate(canvas.width,0);ctx.scale(-1,1)}
  ctx.drawImage(source,(w-sw)/2,(h-sh)/2,sw,sh,0,0,canvas.width,canvas.height);
  stop();
  show('check','이 사진으로 볼까요?','눈, 코, 입과 턱선이 잘 보이는지 확인해 주세요.',['read','again','other']);
}
$('shoot').onclick=()=>{
  try{preview(video,video.videoWidth,video.videoHeight,true)}
  catch{failure('사진을 찍지 못했어요. 다시 시도해 주세요.')}
};
$('choose').onclick=$('other').onclick=()=>{
  if(mode==='waiting'||mode==='camera')exit();
  file.click();
};
file.onchange=async()=>{
  const photo=file.files[0];
  if(!photo)return;
  clean();
  const current=session;
  if(photo.size>25*1024*1024)return failure('25MB 이하의 사진을 선택해 주세요.');
  show('loading','사진을 여는 중');
  const url=URL.createObjectURL(photo);
  try{
    const img=new Image();
    img.src=url;
    await img.decode();
    if(current===session)preview(img,img.naturalWidth,img.naturalHeight,false);
  }catch{
    if(current===session)failure('이 사진을 열 수 없어요. JPG, PNG 또는 WebP 사진을 선택해 주세요.');
  }finally{URL.revokeObjectURL(url)}
};
function element(tag,text){
  const node=document.createElement(tag);
  node.textContent=text;
  return node;
}
function render({title,hint,items,count}){
  $('count').textContent='대표 풀이 · '+items[0].name+'  |  '+count+'개 부위 풀이'+(count<6?' · '+(6-count)+'개 보류':'');
  const rows=items.map(({name,area,reason,metrics,body,source,tradition})=>{
    const article=document.createElement('article'), h=element('h3',name);
    h.append(element('small',area));
    article.append(h);
    if(reason){
      article.append(element('p','풀이 보류 · '+reason));
      return article;
    }
    article.append(element('strong',metrics.map(m=>m.word).join(' · ')));
    if(body!==hint)article.append(element('p',body));
    const details=document.createElement('details');
    details.append(element('summary','사진에서 잰 비율과 문헌 근거'));
    const dl=document.createElement('dl');
    for(const {label,value} of metrics)dl.append(element('dt',label),element('dd',value));
    details.append(dl);
    if(metrics.some(m=>m.border))details.append(element('p','구간 경계에 가까운 값이 있어 촬영 각도에 따라 풀이가 달라질 수 있어요.'));
    details.append(element('p',tradition),element('cite',source));
    article.append(details);
    return article;
  });
  $('story').replaceChildren(...rows);
  show('result',title,hint);
}
$('read').onclick=async()=>{
  const current=session;
  show('analyze','관상을 읽고 있어요','처음에는 분석 도구를 불러오는 데 시간이 걸릴 수 있어요.');
  let timer;
  try{
    loading??=loadModel().catch(e=>{loading=null;throw e});
    const model=await Promise.race([loading,new Promise((_,reject)=>{timer=setTimeout(reject,40000)})]);
    if(current!==session)return;
    const {width,height}=canvas;
    const flip=document.createElement('canvas');
    flip.width=width;flip.height=height;
    let reading;
    try{
      const context=flip.getContext('2d');
      context.translate(width,0);
      context.scale(-1,1);
      context.drawImage(canvas,0,0);
      const first=model.detect(canvas);
      const second=first.faceLandmarks.length===1?model.detect(flip):first;
      reading=interpret(first,second,width,height);
    }finally{flip.width=flip.height=0}
    clearPhoto();
    if(reading.error)failure(reading.error);
    else render(reading);
  }catch{
    if(current===session)show('check','분석을 완료하지 못했어요','인터넷 연결을 확인하고 다시 시도해 주세요. 계속 실패하면 최신 Chrome이나 Safari로 열어 주세요.',['read','again','other']);
  }finally{clearTimeout(timer)}
};

const sharePanel=$('sharePanel'), message=$('message');
const siteUrl='https://slim8020.github.io/index.html';
function prepareShare(result){
  // Share only the two public story strings. Never attach a photo or measurements.
  const caption=result
    ? '🌙 월하관상 · '+$('title').textContent+'\n'+$('hint').textContent+'\n\n너의 관상도 확인해 봐!'
    : '🌙 월하관상 · 얼굴에 담긴 나의 관상은?\n사진 한 장으로 재미로 보는 관상, 같이 해 봐!';
  message.value=caption+'\n'+siteUrl;
  $('feedback').textContent='';
  $('send').hidden=typeof navigator.share!=='function';
  $('shareInfo').textContent=(result?'얼굴 사진과 측정값은 공유되지 않아요. ':'')+
    ($('send').hidden?'아래 문구를 복사해 카카오톡 대화방에 붙여넣어 주세요.':'공유창에서 카카오톡을 선택하거나 아래 문구를 복사해 주세요.');
  sharePanel.showModal();
  sharePanel.scrollTop=0;
}
$('shareSite').onclick=()=>prepareShare(false);
$('shareResult').onclick=()=>prepareShare(true);
$('shareClose').onclick=()=>sharePanel.close();
sharePanel.onclick=e=>{if(e.target===sharePanel)sharePanel.close()};
sharePanel.onclose=()=>{message.value='';$('feedback').textContent=''};
$('send').onclick=async()=>{
  $('feedback').textContent='';
  try{
    await navigator.share({text:message.value});
  }catch(error){
    if(error.name!=='AbortError')$('feedback').textContent='공유창을 열 수 없어요. 문구를 복사해 카카오톡에 붙여넣어 주세요.';
  }
};
$('copy').onclick=async()=>{
  try{
    await navigator.clipboard.writeText(message.value);
    $('feedback').textContent='복사했어요. 카카오톡 대화방에 붙여넣어 주세요.';
  }catch{
    message.focus();
    message.select();
    $('feedback').textContent='자동 복사가 차단됐어요. 선택된 문구를 직접 복사해 주세요.';
  }
};
