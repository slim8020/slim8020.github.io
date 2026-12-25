import {interpret,chapters as stories} from './reading.js?v=11';
import {english,spanish,t} from './language.js?v=11';
const linkSharing = english || spanish;

for(const link of document.querySelectorAll('a[hreflang]')){
  link.addEventListener('click',()=>{
    try{localStorage.setItem('wolha.language',link.hreflang)}catch{}
  });
}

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
  show('error',t('다시 시도해 주세요',"Please try again", "Inténtalo de nuevo"),message,['again','other']);
}
function exit(){
  if($('sharePanel').open)$('sharePanel').close();
  clean();
  panel.close();
}
$('guide').onclick=()=>show('tips',t('이용 안내',"How it works", "Cómo funciona"));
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
  if(!navigator.mediaDevices?.getUserMedia)return failure(t('이 브라우저에서는 카메라를 열 수 없어요. 기본 브라우저로 열거나 사진을 선택해 주세요.',"This browser cannot access the camera. Use your default browser or choose a photo.", "Este navegador no puede acceder a la cámara. Usa el navegador predeterminado o elige una foto."));
  show('waiting',t('카메라 연결 중',"Connecting to your camera", "Conectando con la cámara"),t('브라우저에서 카메라 사용을 허용해 주세요.',"Allow camera access when your browser asks.", "Permite el acceso a la cámara cuando lo solicite el navegador."),['other']);
  try{
    const next=await navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:'user',width:{ideal:1280},height:{ideal:960}}});
    if(session!==current){next.getTracks().forEach(t=>t.stop());return}
    stream=next;
    stream.getVideoTracks()[0].onended=()=>{if(current===session)failure(t('카메라 연결이 끊어졌어요. 다시 연결하거나 사진을 선택해 주세요.',"The camera disconnected. Reconnect it or choose a photo.", "Se desconectó la cámara. Vuelve a conectarla o elige una foto."))};
    video.srcObject=stream;
    $('shoot').disabled=true;
    show('camera',t('얼굴을 맞춰 주세요',"Center your face", "Centra tu rostro"),t('카메라를 팔 길이만큼 떨어뜨리고 입을 편히 다문 채 정면을 봐 주세요.',"Hold the camera at arm’s length. Look straight ahead with your lips gently closed.", "Estira el brazo y mira de frente con los labios juntos y relajados."),['shoot','other']);
    await video.play();
    if(current===session)$('shoot').disabled=false;
  }catch(e){
    if(session!==current)return;
    const errors={
      NotAllowedError:t('카메라 접근이 차단됐어요. 주소창의 사이트 설정에서 카메라를 허용하거나 사진을 선택해 주세요.',"Camera access is blocked. Allow it in your browser’s site settings or choose a photo.", "El acceso a la cámara está bloqueado. Actívalo en los ajustes del sitio o elige una foto."),
      NotFoundError:t('연결된 카메라가 없어요. 카메라를 연결하거나 사진을 선택해 주세요.',"No camera found. Connect one or choose a photo.", "No se encontró ninguna cámara. Conecta una o elige una foto."),
      NotReadableError:t('다른 앱이 카메라를 사용 중일 수 있어요. 그 앱을 닫거나 사진을 선택해 주세요.',"Another app may be using the camera. Close it or choose a photo.", "Otra aplicación podría estar usando la cámara. Ciérrala o elige una foto.")
    };
    failure(errors[e.name]||t('카메라를 켤 수 없어요. 다른 브라우저로 열거나 사진을 선택해 주세요.',"Unable to start the camera. Try another browser or choose a photo.", "No se pudo iniciar la cámara. Prueba otro navegador o elige una foto."));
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
  show('check',t('이 사진으로 볼까요?',"Use this photo?", "¿Usamos esta foto?"),t('눈, 코, 입과 턱선이 잘 보이는지 확인해 주세요.',"Make sure your eyes, nose, mouth and jawline are clear.", "Comprueba que se vean bien los ojos, la nariz, la boca y la mandíbula."),['read','again','other']);
}
$('shoot').onclick=()=>{
  try{preview(video,video.videoWidth,video.videoHeight,true)}
  catch{failure(t('사진을 찍지 못했어요. 다시 시도해 주세요.',"Couldn’t take the photo. Please try again.", "No se pudo tomar la foto. Inténtalo de nuevo."))}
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
  if(photo.size>25*1024*1024)return failure(t('25MB 이하의 사진을 선택해 주세요.',"Choose a photo up to 25 MB.", "Elige una foto de hasta 25 MB."));
  show('loading',t('사진을 여는 중',"Opening your photo", "Abriendo la foto"));
  const url=URL.createObjectURL(photo);
  try{
    const img=new Image();
    img.src=url;
    await img.decode();
    if(current===session)preview(img,img.naturalWidth,img.naturalHeight,false);
  }catch{
    if(current===session)failure(t('이 사진을 열 수 없어요. JPG, PNG 또는 WebP 사진을 선택해 주세요.',"Couldn’t open this photo. Try a JPG, PNG or WebP file.", "No se pudo abrir la imagen. Prueba con un archivo JPG, PNG o WebP."));
  }finally{URL.revokeObjectURL(url)}
};
function element(tag,text){
  const node=document.createElement(tag);
  node.textContent=text;
  return node;
}
function render({title,hint,items,count}){
  // A new tab receives only titles from the public catalogue. No image or landmarks.
  const titles=items.filter(item=>!item.reason).map(item=>item.title);
  $('fullReading').onclick=()=>{
    let next;
    try{
      next=window.open('','_blank');
      if(!next)throw Error();
      next.opener=null;
      next.sessionStorage.setItem('wolha.preview',JSON.stringify({english,spanish,titles}));
      next.location.replace('/wolha-reading/');
    }catch{
      next?.close();
      for(const row of $('story').querySelectorAll('[data-reading]'))row.hidden=false;
      $('extras').hidden=true;
    }
  };
  $('extras').hidden=false;
  $('count').textContent=spanish
    ? items[0].name+' · '+count+' de 6 zonas analizadas'
    : english
    ? 'In focus · '+items[0].name+' | '+count+' of 6 areas read'
    : '대표 풀이 · '+items[0].name+'  |  '+count+'개 부위 풀이'+(count<6?' · '+(6-count)+'개 보류':'');
  const rows=items.map(({name,reason,title:heading,body,example,caution})=>{
    const article=document.createElement('article'), h=element('h3',name);
    article.append(h);
    if(reason){
      article.append(element('p',t('풀이 보류 · ',"Skipped · ", "Sin lectura · ")+reason));
      return article;
    }
    article.append(element('strong',heading));
    for(const text of [body!==hint?body:'',example,t('조심할 점 · ','What to watch for · ', "Ten en cuenta · ")+caution]){
      if(!text)continue;
      const line=element('p',text);
      line.dataset.reading='';
      line.hidden=true;
      article.append(line);
    }
    return article;
  });
  $('story').replaceChildren(...rows);
  show('result',title,hint);
}
$('read').onclick=async()=>{
  const current=session;
  show('analyze',t('관상을 읽고 있어요',"Reading your features", "Analizando tus rasgos"),t('처음에는 분석 도구를 불러오는 데 시간이 걸릴 수 있어요.',"The first reading may take a moment while the tools load.", "La primera lectura puede tardar un poco mientras se cargan las herramientas."));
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
    if(current===session)show('check',t('분석을 완료하지 못했어요',"Couldn’t finish the reading", "No se pudo completar la lectura"),t('인터넷 연결을 확인하고 다시 시도해 주세요. 계속 실패하면 최신 Chrome이나 Safari로 열어 주세요.',"Check your internet connection and try again. If the problem continues, open this page in the latest Chrome or Safari.", "Comprueba tu conexión y vuelve a intentarlo. Si el problema persiste, usa la última versión de Chrome o Safari."),['read','again','other']);
  }finally{clearTimeout(timer)}
};

const sharePanel=$('sharePanel'), message=$('message');
const siteUrl=spanish?'https://moon.noleunja.com/es/':english?'https://moon.noleunja.com/en/':'https://moon.noleunja.com/';
const storyKey=title=>'#story-'+(spanish ? title.normalize('NFD').replace(/[\u0300-\u036f]/g,'') : title).toLowerCase().replace(/’/g,'').replace(/[^a-z0-9]+/g,'-');
let noticeTimer;
async function copyLink(result){
  const url=result?siteUrl+storyKey($('title').textContent):siteUrl;
  try{
    await navigator.clipboard.writeText(url);
    const notice=$('notice');
    (result?$('result'):document.body).append(notice);
    notice.textContent=spanish?'Enlace copiado':result?'Reading link copied':'Link copied';
    clearTimeout(noticeTimer);
    noticeTimer=setTimeout(()=>{notice.textContent=''},2400);
  }catch{
    message.value=url;
    $('send').hidden=typeof navigator.share!=='function';
    $('shareInfo').textContent=spanish?'Copia el enlace o usa el menú para compartir.':'Select and copy the link below, or use the share menu if available.';
    sharePanel.showModal();
    message.focus();
    message.select();
  }
}
function prepareShare(result){
  if(linkSharing)return copyLink(result);
  // Share only the two public story strings. Never attach a photo or measurements.
  const caption=result
    ? '🌙 '+$('title').textContent+'\n'+$('hint').textContent+'\n\n너의 관상도 확인해 봐!'
    : '🌙 월하관상 · 얼굴에 담긴 나의 관상은?\n사진 한 장으로 재미로 보는 관상, 같이 해 봐!';
  message.value=caption+'\n'+siteUrl;
  $('feedback').textContent='';
  $('send').hidden=typeof navigator.share!=='function';
  $('shareInfo').textContent=(result?'얼굴 사진과 얼굴 정보는 공유되지 않아요. ':'')+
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
    await navigator.share(linkSharing?{url:message.value}:{text:message.value});
  }catch(error){
    if(error.name!=='AbortError')$('feedback').textContent=t('공유창을 열 수 없어요. 문구를 복사해 카카오톡에 붙여넣어 주세요.',"The share menu couldn’t open. Copy the text and paste it into a chat.", "No se pudo abrir el menú. Copia el enlace y pégalo en el chat.");
  }
};
if(linkSharing){
  $('startReading').onclick=exit;
  function openStory(){
    if(panel.open)return;
    for(const chapter of stories){
      const i=chapter.titles.findIndex((title,k)=>storyKey(title)===location.hash||(!spanish && storyKey(chapter.legacyTitles[k])===location.hash));
      if(i<0)continue;
      history.replaceState(null,'',location.pathname+location.search);
      show('shared',chapter.titles[i],chapter.lines[i],['startReading']);
      return;
    }
  }
  window.addEventListener('hashchange',openStory);
  openStory();
}
$('copy').onclick=async()=>{
  try{
    await navigator.clipboard.writeText(message.value);
    $('feedback').textContent=t('복사했어요. 카카오톡 대화방에 붙여넣어 주세요.',"Copied. Paste the message into your chat.", "Enlace copiado. Ya puedes pegarlo en el chat.");
  }catch{
    message.focus();
    message.select();
    $('feedback').textContent=t('자동 복사가 차단됐어요. 선택된 문구를 직접 복사해 주세요.',"Your browser blocked automatic copying. Copy the selected text manually.", "El navegador bloqueó la copia automática. Copia el enlace seleccionado.");
  }
};
