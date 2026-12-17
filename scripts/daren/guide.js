"use strict";
const $=id=>document.getElementById(id),D=JSON.parse($('data').textContent),S=D.src,C=D.chapters;
const fmt=(x,n=1)=>Number(x).toFixed(n).replace('.',','),stamp=t=>String(Math.floor(t/60)).padStart(2,'0')+':'+fmt(t%60,2).padStart(5,'0');
const put=(id,t)=>$(id).textContent=t;
const uri=(s,t)=>'https://www.youtube.com/watch?v='+s.id+'&t='+Math.floor(t)+'s';
function plot(){
 const j=+$('seek').value,amount=+$('strength').value/100;
 for(const [k,c] of D.compare.entries()){const id=k?'b':'a';$(id).src=c.images[j];put('t'+id,stamp(c.t0+j/6))}
 put('secs','+'+fmt(j/6,2)+' s');put('gain',Math.round(amount*100)+'%');
 const alt=D.compare[1].points.map((p,i)=>p.map((v,k)=>{const u=i/12;return v+(amount-1)*D.off[i][k]-($('drift').checked?[26,15][k]*u*u*(3-2*u):0)}))
 put('net',fmt(Math.hypot(...alt[12]))+' px');put('length',fmt(alt.slice(1).reduce((sum,[x,y],i)=>sum+Math.hypot(x-alt[i][0],y-alt[i][1]),0))+' px');
 const unit=7.3,ox=308,oy=168;let svg='';
 for(let k=-8;k<=3;k++)svg+='<path stroke="#354152" d="M'+(ox+k*unit*5)+' 0v284 M0 '+(oy+k*unit*5)+'h420"/>';
 const coord=([x,y])=>[ox+x*unit,oy+y*unit];
 for(const [i,points] of [D.compare[0].points,D.compare[1].points,alt].entries()){
    const col=['#7fe4bd','#ffab77','#96bcff'][i];
    const [x,y]=coord(points[j]);
    svg+='<polyline points="'+points.map(p=>coord(p).join(',')).join(' ')+'" fill="none" stroke="'+col+'" stroke-width="2.5" '+(i===2?'stroke-dasharray="6 4"':'')+'/>';
    svg+='<circle cx="'+x+'" cy="'+y+'" r="5" fill="'+col+'" stroke="#0a0d14" stroke-width="1.5"/>';
 }
 $('paths').innerHTML=svg+'<circle cx="'+ox+'" cy="'+oy+'" r="4.5" fill="#fff"/><text x="319" y="161" font-family="Consolas,monospace" font-size="13" fill="#ced7e5">awal</text>';
}
for (const id of ['strength','seek','drift'])$(id).oninput=plot;
for (const id of ['prev','next'])$(id).onclick=()=>{$('seek').value=+$('seek').value+(id==='next'?1:-1);plot()};
for(const id of ['old','reset'])$(id).onclick=()=>{$('strength').value=id==='old'?100:15;$('drift').checked=id==='reset';plot()};
let chapter=4,frame=0,index=1;
function chooseFrame(k){
 frame=k;const c=C[chapter],p=c.samples[k],s=S[c.i],t=p.f/s.fps;
 $('shot').src=p.im;$('shot').alt=c.name+' · '+stamp(t);
 $('dots').innerHTML=$('markers').checked?p.dots.map(([x,y],i)=>'<span class="spot" style="left:'+x+'%;top:'+y+'%;background:'+(i?'var(--green)':'var(--orange)')+'"></span>').join(''):'';
 $('markerLabel').style.visibility=p.dots.length?'visible':'hidden';
 put('stamp',stamp(t)+'  ·  f'+p.f);put('luma','Y′ '+fmt(s.level[p.f])+'  ·  terang '+fmt(s.bright[p.f])+'%');$('open').href=uri(s,t);
 [...$('stills').children].forEach((b,j)=>b.setAttribute('aria-pressed',k===j));
}
function choose(n){
 chapter=(n+C.length)%C.length;const c=C[chapter],s=S[c.i];
 $('chapter').value=chapter;put('which',c.name);put('detail',c.detail);put('tip',c.tip);
 put('where',s.label+'  /  '+stamp(c.samples[0].f/s.fps)+' – '+stamp(c.samples.at(-1).f/s.fps));
 $('stills').replaceChildren();
 c.samples.forEach((p,k)=>{const b=document.createElement('button');b.setAttribute('aria-label','Lihat frame '+p.f);b.innerHTML='<img alt="" src="'+p.im+'"><small>'+p.f+'</small>';b.onclick=()=>chooseFrame(k);$('stills').append(b)});
 [...$('selection').children].forEach((b,k)=>b.setAttribute('aria-pressed',c.i===k));chooseFrame(0);pickVideo(c.i,c.samples[0].f)
}
function timeline(){
 const s=S[index],f=s.step*Number($('pick').value),t=f/s.fps;
 $('poster').src=s.previews[Number($('pick').value)];put('timeline',s.label);put('now',stamp(t));put('meta','f'+f+'  ·  Y′ '+fmt(s.level[f])+'  ·  terang '+fmt(s.bright[f])+'%');$('link').href=uri(s,t);
 const ctx=$('probe').getContext('2d'),w=1120,h=220;
 ctx.clearRect(0,0,w,h);ctx.strokeStyle='#384456';ctx.lineWidth=1;
 for(let j=0;j<5;j++){ctx.beginPath();ctx.moveTo(0,j*54+1);ctx.lineTo(w,j*54+1);ctx.stroke()}
 ctx.beginPath();ctx.moveTo(0,h);for(let j=0;j<s.n;j++)ctx.lineTo(w*j/(s.n-1),h-3-s.level[j]*(h-6)/255);ctx.lineTo(w,h);ctx.closePath();ctx.fillStyle='#7fe4bd95';ctx.fill();
 ctx.fillStyle='#ffab77';ctx.fillRect(Math.min(w-4,Math.max(0,w*f/(s.n-1)-2)),0,4,h)
}
function pickVideo(i,f=0){
 index=i;const s=S[i];$('pick').max=Math.floor((s.n-1)/s.step);$('pick').value=Math.round(f/s.step);
 [...$('rows').children].forEach((r,k)=>r.classList.toggle('active',i===k));timeline()
}
S.slice(0,7).forEach((s,i)=>{
 const b=document.createElement('button');b.textContent=s.label;b.onclick=()=>choose(C.findIndex(c=>c.i===i));$('selection').appendChild(b);
 const r=document.createElement('tr');r.innerHTML='<td><button>'+s.label+'</button></td>'+[stamp(s.duration),s.fps===30?'30':'23,976',s.n,fmt(s.med,3)+'%',fmt(s.p90,3)+'%',fmt(s.valid,1)+'%'].map(a=>'<td>'+a+'</td>').join('');r.onclick=()=>pickVideo(i);$('rows').appendChild(r)
});
C.forEach((c,i)=>$('chapter').add(new Option((i+1)+' · '+c.name,i)));
$('chapter').onchange=()=>choose(+$('chapter').value);$('before').onclick=()=>choose(chapter-1);$('after').onclick=()=>choose(chapter+1);
$('markers').onchange=()=>chooseFrame(frame);$('pick').oninput=timeline;
$('probe').onclick=e=>{$('pick').value=Math.round(e.offsetX/$('probe').clientWidth*Number($('pick').max));timeline()};
plot();choose(4);
