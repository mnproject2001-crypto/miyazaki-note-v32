const q=sel=>document.querySelector(sel), dots=sel=>Array.from(document.querySelectorAll(sel)), viewer=q('#viewer'),visor=q('#visor'),toc=q('#toc');
const offline=typeof PACK!=='undefined';
let current='',urlObj=null;
const media=fn=>offline?ASSETS[fn]:fn;
function large(src,desc){
 let el=document.createElement('img');el.src=src;el.alt=desc;visor.replaceChildren(el);viewer.showModal();visor.scrollLeft=0;
}
function extra(path){
 const url=media(path),str=atob(url.split(',')[1]),u8=new Uint8Array(str.length);
 for(let i=0;i<str.length;i++)u8[i]=str.charCodeAt(i);
 if(path.endsWith('.zip')){const dl=document.createElement('a');dl.href=URL.createObjectURL(new Blob([u8],{type:'application/zip'}));dl.download=path;dl.click();setTimeout(()=>URL.revokeObjectURL(dl.href),30000);return}const vid=path.endsWith('.mp4');
 const el=document.createElement(vid?'video':'iframe');
 if(vid)el.controls=true;
 urlObj=URL.createObjectURL(new Blob([u8],{type:vid?'video/mp4':'text/html;charset=utf-8'}));el.src=urlObj;el.title='実験を動かす';visor.replaceChildren(el);viewer.showModal();
}
function rub(off){
 document.body.classList.toggle('off',off);q('#ruby').textContent=off?'ふりがな ＋':'ふりがな ✓';q('#ruby').setAttribute('aria-pressed',String(!off));
}
try{rub(sessionStorage.getItem('r24')==='off')}catch(err){}
q('#ruby').onclick=()=>{rub(!document.body.classList.contains('off'));try{sessionStorage.setItem('r24',document.body.classList.contains('off')?'off':'on')}catch(err){}};
q('#list').onclick=()=>toc.showModal();
q('#up').onclick=()=>window.scrollTo(0,0);
for(const el of dots('.close'))el.onclick=()=>el.closest('dialog').close();
viewer.addEventListener('close',()=>{visor.replaceChildren();if(urlObj){URL.revokeObjectURL(urlObj);urlObj=null}});
function show(){
 const parts=location.hash.slice(1).split('/');
 let anchor='';
 if(offline){
  const which=Object.hasOwn(PACK,parts[0])?parts[0]:'index';
  anchor=parts[1]||'';
  if(current!==which){
   current=which;let t=PACK[which];q('#root').innerHTML=t[1];document.title=t[0]+'｜消えた9万票を追いかけて';document.body.dataset.page=which;
   for(let el of dots('img[data-file]'))el.src=media(el.dataset.file);
  }
 }else{current=document.body.dataset.page;anchor=parts[0]}
 document.body.classList.toggle('book',['calc','research'].includes(current));document.body.classList.toggle('refs',current==='sources');
 q('#ruby').hidden=['calc','research','sources'].includes(current);
 if(q('#total')){
  const update=()=>{let sum=q('#total').checked?505270:485650;
   let d=Math.round(sum*(q('#share').checked?120470/505270:28450/485650));
   let f=n=>n.toLocaleString('ja-JP');q('#val').textContent=f(d)+'票差　／　あと '+f(120470-d)+'票';q('#fill').style.width=(d/120470*100)+'%';};
  q('#total').onchange=q('#share').onchange=update;update();
 }
 if(toc.open)toc.close();
 if(viewer.open)viewer.close();
 if(anchor){const node=document.getElementById(anchor);if(node){if(node.id==='crosswalk')node.open=true;if(node.parentElement.closest('details'))node.parentElement.closest('details').open=true;requestAnimationFrame(()=>node.scrollIntoView({block:'start'}));return;}}
 scrollTo(0,0);
}
document.addEventListener('click',ev=>{
 const a=ev.target.closest('a');
 if(a){
  if(toc.open)toc.close();
  const path=a.getAttribute('href');
  if(offline&&path&&path[0]!=='#'&&!path.startsWith('https:')&&!path.startsWith('http:')&&Object.hasOwn(ASSETS,path)){ev.preventDefault();extra(path);return}
  if(path===location.hash){ev.preventDefault();show()}
  return;
 }
 const zoom=ev.target.closest('.zoom');
 if(zoom){const el=zoom.querySelector('img');large(el.src,el.alt);return}
 const mov=ev.target.closest('[data-move]');
 if(mov){
  const div=mov.nextElementSibling;
  if(div.childElementCount){div.replaceChildren();mov.textContent='▶　もう一度見る';return}
  const b=document.createElement('button'),im=document.createElement('img');
  b.className='zoom';im.src=media(mov.dataset.move);im.alt=mov.parentElement.querySelector('figcaption').textContent;b.appendChild(im);div.appendChild(b);mov.textContent='■　閉じる';
 }
});
window.addEventListener('hashchange',()=>{
 // The shared reader distinguishes a section jump from a history traversal.
 if (offline || !document.getElementById('miya-reader')) show();
});
show();
