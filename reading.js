import {t,english,spanish} from './language.js?v=11';
import {chapters as ko} from './stories.js?v=12';
import {chapters as en} from './en/stories.js?v=9';
import {chapters as es} from './es/stories.js?v=11';
export const chapters = spanish ? es : english ? en : ko;

// Both passes use the same *unmirrored* index conventions on their own image.
// Distances, paired means and relative angles are invariant under reflection.
const retry=t('얼굴 기준점이 선명하지 않아요. 이마와 턱을 가리지 말고 밝은 곳에서 찍어 주세요.',"Your features aren’t clear enough. Try brighter light and keep your forehead and chin visible.", "No se distinguen bien tus rasgos. Busca más luz y deja visibles la frente y el mentón.");
const angle=(x,y)=>Math.atan2(y,x)*180/Math.PI;
function measure(result,w,h){
  const faces=result.faceLandmarks;
  if(!faces?.length)return {error:t('얼굴을 찾지 못했어요. 밝은 곳에서 정면을 바라봐 주세요.',"No face found. Look straight at the camera in good light.", "No se detectó ningún rostro. Mira de frente a la cámara con buena luz.")};
  if(faces.length!==1)return {error:t('여러 얼굴이 보여요. 한 사람만 나온 사진을 골라 주세요.',"We found more than one face. Choose a photo with just you in it.", "Hay varias caras en la foto. Elige una en la que solo aparezcas tú.")};
  const points=faces[0];
  if(!w||!h||points.length<468 || points.some(p=>!p||!Number.isFinite(p.x+p.y)))return {error:retry};
  const p=points.map(({x,y})=>[x*w,y*h]);
  const dx=(i,j)=>p[j][0]-p[i][0], dy=(i,j)=>p[j][1]-p[i][1];
  const d=(i,j)=>Math.hypot(dx(i,j),dy(i,j));
  const W=d(234,454), H=d(10,152), jaw=d(172,397);
  const edge=[10,54,284,127,356,234,454,172,397,152];
  if(W<85||edge.some(i=>[points[i].x,points[i].y].some(v=>v<.005||v>.995)))
    return {error:t('얼굴이 너무 작거나 잘렸어요. 얼굴 전체가 화면 가운데에 또렷하게 나오도록 찍어 주세요.',"Your face is too small or partly cropped. Center your whole face in the frame.", "Tu rostro se ve muy pequeño o cortado. Centra la cara completa en la imagen.")};
  const m=result.facialTransformationMatrixes?.[0]?.data;
  const tilt=m?Math.abs(angle(m[10],m[9])):0;
  const turn=m?Math.abs(angle(m[10],m[8])):0;
  if(tilt>19||turn>16||Math.abs(d(1,234)-d(1,454))/W>.21)
    return {error:t('얼굴 각도에 따라 비율이 달라져요. 턱을 들거나 숙이지 말고 카메라 정면을 봐 주세요.',"The angle can change the proportions. Look straight at the camera and keep your chin level.", "El ángulo cambia las proporciones. Mira de frente sin subir ni bajar la barbilla.")};
  const E=(d(33,133)+d(362,263))/2, G=d(133,362), N=d(98,327), M=d(61,291);
  if(Math.min(E,G,N,M)<8||H<W*.75||H>W*2)return {error:retry};
  // Positive when the outer corners are above the inner corners.
  const lift=(i,j)=>(dx(33,263)*dy(i,j)-dy(33,263)*dx(i,j))/d(33,263);
  const direction=Math.sign(lift(10,152));
  const eyeAngle=direction*Math.asin(Math.max(-1,Math.min(1,(lift(33,133)/d(33,133)+lift(263,362)/d(263,362))/2)))*180/Math.PI;
  const bow=(i,j,k)=>Math.abs(dx(i,k)*dy(i,j)-dy(i,k)*dx(i,j))/d(i,k)**2;
  const expression=Object.fromEntries((result.faceBlendshapes?.[0]?.categories||[]).map(c=>[c.categoryName,c.score]));
  const expressive=(...names)=>Math.max(...names.map(k=>expression[k]||0))>.55;
  const closed=expressive('eyeBlinkLeft','eyeBlinkRight')||Math.min(d(159,145),d(386,374))/E<.09;
  const frown=expressive('browDownLeft','browDownRight');
  const raised=expressive('browInnerUp','browOuterUpLeft','browOuterUpRight');
  const open=d(13,14)/M>.13||expressive('jawOpen');
  const smile=expressive('mouthSmileLeft','mouthSmileRight','mouthPucker','mouthFunnel','mouthStretchLeft','mouthStretchRight');
  if(open && d(13,14)/M>.30)return {error:t('입을 크게 벌리면 턱선과 입술 비율이 달라져요. 입을 편히 다물고 다시 찍어 주세요.',"An open mouth changes the jaw and lip measurements. Try again with your lips gently closed.", "Abrir la boca altera las medidas de la mandíbula y los labios. Prueba de nuevo con los labios juntos y relajados.")};
  const values=[
    H/W,jaw/W,
    (d(70,107)+d(300,336))/(2*E),(bow(70,105,107)+bow(300,334,336))/2,
    G/E,eyeAngle,
    N/G,d(168,2)/H,
    d(54,284)/W,d(55,285)/G,
    M/N,(d(0,13)+d(14,17))/M
  ];
  if(values.some(v=>!Number.isFinite(v)))return {error:retry};
  const skip=[expressive('jawOpen')||d(13,14)/M>.22?t('입을 벌려 턱선이 달라질 수 있어요.',"An open mouth can change the outline of your jaw.", "Abrir la boca puede cambiar la forma de la mandíbula."):'',raised||frown?t('눈썹을 움직여 굽기를 읽기 어려워요.',"Brow movement makes it hard to measure the arch.", "El movimiento de las cejas dificulta medir el arco."):'',
    closed?t('눈을 감거나 가늘게 뜨면 눈매를 읽기 어려워요.',"Your eyes appear closed or narrowed, which can affect the measurement.", "Cerrar o entrecerrar los ojos puede alterar la medición."):'','',
    frown?t('미간에 힘이 들어가 눈썹 사이 간격이 달라질 수 있어요.',"Drawing your brows together can change the gap between them.", "Fruncir el ceño cambia la distancia entre las cejas."):'',
    smile||open?t('웃거나 입을 움직이면 입술의 윤곽이 달라져요.',"Smiling or moving your mouth can change the outline of your lips.", "Sonreír o mover la boca cambia el contorno de los labios."):''];
  return {values,skip};
}

// Percentage bands (except the eye angle). Editorial comparisons only, not clinical norms.
export const bands=[
  [1.20,1.30,.04],[.74,.80,.035],
  [1.42,1.62,.12],[.075,.125,.04],
  [1.04,1.22,.10],[2,6,3],
  [.94,1.08,.09],[.29,.32,.022],
  [.80,.85,.035],[.66,.80,.11],
  [1.36,1.56,.12],[.24,.31,.06]
];
function describe(value,i){
  return i===5?value.toFixed(1)+'°':(100*value).toFixed(1)+'%';
}
export function interpret(original,mirrored,w,h){
  const a=measure(original,w,h), b=measure(mirrored,w,h);
  if(a.error||b.error)return {error:a.error||b.error};
  // Apply the same precision used in the UI so a displayed boundary is reproducible.
  const mean=a.values.map((v,i)=>Number(((v+b.values[i])/2).toFixed(i===5?1:3)));
  const groups=mean.map((v,i)=>v<bands[i][0]?0:v<bands[i][1]?1:2);
  const items=chapters.map(({name,area,axes,lines,titles,examples,cautions},j)=>{
    const i=j*2;
    let reason=a.skip[j]||b.skip[j];
    if(!reason && [i,i+1].some(k=>Math.abs(a.values[k]-b.values[k])>bands[k][2]))
      reason=t('좌우로 뒤집어 다시 잰 값의 차이가 커서 이 부위는 풀이를 보류했어요.',"The original and mirrored measurements differed too much for this reading.", "Las medidas de la foto original y su reflejo difieren demasiado.");
    if(reason)return {name,area,reason,unstable:!a.skip[j]&&!b.skip[j]};
    const metrics=axes.map(([label,...words],k)=>{
      const n=i+k;
      const border=bands[n].slice(0,2).some(edge=>Math.abs(mean[n]-edge)<=Math.max(n===5?.25:.003,Math.abs(a.values[n]-b.values[n])/2));
      return {label,value:describe(mean[n],n),word:words[groups[n]],border};
    });
    const index=3*groups[i]+groups[i+1];
    // Editorial ordering only. A single extreme value cannot dominate two features.
    const emphasis=[i,i+1].reduce((sum,k)=>{
      const [lo,hi]=bands[k];
      return sum+Math.min(1,Math.abs(mean[k]-(lo+hi)/2)/(hi-lo));
    },0);
    return {name,area,metrics,body:lines[index],title:titles[index],example:examples[index],caution:cautions[index],emphasis};
  });
  const count=items.filter(item=>!item.reason).length;
  if(count<3){
    const unstable=items.filter(item=>item.unstable).length;
    const advice=unstable>=2?t('조명을 밝게 하고 얼굴을 조금 더 크게 찍어 주세요.',"Try brighter light and fill a little more of the frame with your face.", "Busca más luz y acerca un poco el rostro."):t('입을 다물고 눈과 눈썹에 힘을 빼고 정면을 봐 주세요.',"Relax your eyes and brows, close your lips gently and face the camera.", "Relaja los ojos y las cejas, junta los labios y mira de frente.");
    return {error:t('여섯 부위 중 ',"Areas measured reliably: ", "Zonas medidas con precisión: ")+count+t('곳만 확인됐어요. '," of 6. ", " de 6. ")+advice};
  }
  const lead=items.filter(item=>!item.reason).reduce((best,item)=>item.emphasis>best.emphasis+1e-8?item:best);
  return {title:lead.title,hint:lead.body,items:[lead,...items.filter(item=>item!==lead)],count};
}
