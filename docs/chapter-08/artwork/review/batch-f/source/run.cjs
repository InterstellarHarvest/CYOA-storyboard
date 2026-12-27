const {execFileSync:run}=require('child_process'),fs=require('fs')
const glyphs='25755 65656 34443 65556 74647 74644 34553 55755 72227 11152 55655 44447 57555 57575 25552 65644 25573 65655 34216 72222 55557 55552 55575 55255 55222 71247'.split(' ')
const font=['0E11111F111111','1E11111E11111E','0F10101010100F','1E11111111111E','1F10101E10101F','1F10101E101010','0F10101711110F','1111111F111111','0E04040404040E','0702020212120C','11121418141211','1010101010101F','111B1515111111','11191513111111','0E11111111110E','1E11111E101010','0E11111115120D','1E11111E141211','0F10100E01011E','1F040404040404','1111111111110E','11111111110A04','1111111515150A','11110A040A1111','11110A04040404','1F01020408101F']
let w,h,b
function rect(x,y,a,d,c){let col=parseInt(c,16);for(let j=y;j<y+d;j++)for(let i=x;i<x+a;i++)if(i>=0&&i<w&&j>=0&&j<h)b.writeUIntBE(col,(j*w+i)*3,3)}
function label(x,y,str,c,s=1,mini=false){let z=mini?3:5;x-=Math.floor(((z+1)*str.length-1)*s/2);for(let letter of str){let k=letter.charCodeAt(0)-65;if(letter=="-")rect(x,y+3*s,5*s,s,c);if(letter=="!"){rect(x+2*s,y,s,5*s,c);rect(x+2*s,y+6*s,s,s,c)}if(k>=0){let lines=mini?[...glyphs[k]]:font[k].match(/../g);lines.forEach((r,j)=>{for(let i=0;i<z;i++)if(parseInt(r,16)&(1<<(z-i-1)))rect(x+i*s,y+j*s,s,s,c)})}x+=(z+1)*s}}
function line(x,y,X,Y,c){let l=Math.max(Math.abs(X-x),Math.abs(Y-y));for(let i=0;i<=l;i++)rect(Math.round(x+i*(X-x)/l),Math.round(y+i*(Y-y)/l),1,1,c)}
function panel(x,y,u,v,c='18484b',rim='ffe4ac'){rect(x,y,u,v,'233638');rect(x+1,y+1,u-2,v-2,rim);rect(x+2,y+2,u-4,v-4,c)}
function native(id,file,crop,draw){
 w=id>=8?565:314;h=id>=8?451:206;
 let m=['magick',file,'-crop',crop,'+repage','-alpha','off','-depth','8']
 const mag=(...a)=>run(m[0],[...m.slice(1),...a],{maxBuffer:20000000})
 let pal=mag('-filter','Box','-resize',w+'x'+h+'!','+dither','-colors',id>3?'112':'76','-unique-colors','rgb:-')
 let P=[];for(let i=0;i<pal.length;i+=3)P.push([...pal.slice(i,i+3)])
 let src=mag('-filter','Box','-resize',w*3+'x'+h*3+'!','rgb:-')
 b=Buffer.alloc(w*h*3)
 let grid=[],cache=new Map()
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
 let votes={},best=-1,win
 for(let j=0;j<3;j++)for(let i=0;i<3;i++){
 let pos=((y*3+j)*w*3+x*3+i)*3,key=src.readUIntBE(pos,3)&0xfcfcfc
 let ix=cache.get(key);if(ix===undefined){let d=Infinity;P.forEach(([r,g,b],k)=>{let a=(src[pos]-r)**2+1.3*(src[pos+1]-g)**2+(src[pos+2]-b)**2;if(a<d){ix=k;d=a}});cache.set(key,ix)}
 let s=votes[ix]=(votes[ix]||0)+((i==1&&j==1)?3:1);if(s>best){best=s;win=ix}}
 grid.push(win)}
 grid.forEach((k,i)=>{let N=[grid[i-1],grid[i+1],grid[i+w],grid[i-w]];if(!N.includes(k))for(let j of N)if(j!=null&&N.filter(t=>t===j).length>=3)k=j;b.set(P[k],i*3)})
 draw()
 run('magick',['-size',w+'x'+h,'-depth','8','rgb:-','-strip','PNG8:'+id+'.png'],{input:b})
 run('magick',[id+'.png','-sample','200%','-strip',id+'x.png'])
}
const cream='fff0ce',teal='144548',wine='79251c',sun='ffda69'
function sign(x,y,width,txt,c=teal,fg=cream){panel(x,y,width,15,c);label(x+Math.floor(width/2),y+4,txt,fg)}
function oval(cx,cy,rx,ry,c){for(let y=-ry;y<=ry;y++){let r=Math.round(rx*Math.sqrt(1-y*y/ry/ry));rect(cx-r,cy+y,2*r+1,1,c)}}
const dark='182f34',mint='78c9b1',brass='cf8e38',red='b63c29'
function disk(x,y,r,c){oval(x,y,r,r,c)}
const ink='262c30',paper='ffedc8',ruby='a9281c',grey='b4aeab'
function stamp(x,y,t,c,s=1){label(x,y,t,c,s);if(s>=2)label(x+1,y,t,c,s)}
native(1,'reference.png','764x508+2+2',()=>{
// The line of the slab continues behind the tie.
for(let y of [62,75,89,102]){
rect(106,y,47,1,'795944');rect(107,y+1,44,1,'f9e7cd')
rect(182,y,22,1,'976d4a')
}
for(let y=77;y<111;y++){for(let x=162;x<=180;x++){let p=(y*w+x)*3;b.copy(b,p,p+69,p+72)}}
for(let i=0;i<29;i++){
let x=167-Math.floor(i/7),w=i>22?13-2*(i-22):10+Math.floor(i/6)
if(i>22)x+=i-22
rect(x,77+i,w,1,'69252a')
if(w>3)rect(x+2,77+i,w-3,1,'ab3530')
for(let j=1;j<w-1;j++)if((i+j+2)%10<2)rect(x+j,77+i,1,1,'ffca83')
}
rect(166,77,13,2,'50251c')
for(let y of [123,129,135,141])line(46,y,64,y-3,'4a352b')
})
function scene(id,file,draw,crop='314x206+0+0'){
w=314;h=206;b=run('magick',[file,'-crop',crop,'+repage','-depth','8','rgb:-']);draw()
run('magick',['-size','314x206','-depth','8','rgb:-','-strip','PNG8:'+id+'.png'],{input:b})
run('magick',[id+'.png','-sample','200%','-strip',id+'x.png'])
}
scene(2,'intake.png',()=>{
rect(294,0,20,206,'064548')
rect(295,0,1,206,'13726b')
const flap=['282b31','303139','34353c','35363d','3a3c43','393d44','35383d','32353a','30323a','303139','2e3036','292c32']
for(let y=0;y<=111;y++)for(let x=110;x<257;x++){
let u=x-184,v=y-41,r=Math.hypot(u,v)
if(r>70)continue
let t=(Math.atan2(v,u)/Math.PI+1)*6
let d=Math.min(t%1,1-t%1)*r
rect(x,y,1,1,r<4||d<1.15||r>68?'11141a':d<1.9?'474750':flap[Math.floor(t)%12])
}
const cx=184,cy=135
let original=Buffer.from(b)
for(let [r,c] of [[24,'6b3814'],[23,'a35112'],[21,'ffcc51'],[19,'815119'],[18,'ed9e27'],[7,'ffe99f'],[6,'733e14']])disk(cx,cy,r,c)
for(let x=-22;x<=22;x++){
const y=cy-Math.round(Math.sqrt(22*22-x*x));rect(cx+x,y,1,2,x<6?'fff1a1':'ffd152')
}
for(let j=-4;j<=4;j++){let t= Math.floor(Math.sqrt(16-j*j));let k=((cy+j)*w+cx-t)*3;original.copy(b,k,k,k+3*(2*t+1))}
for(let x of [171,197]){rect(x-2,131,5,1,'ffdc68');rect(x,129,1,5,'fff5b4')}
for(let x=157;x<=211;x++){let i=(w*(143-Math.round(((x-184)/27)**2))+x)*3;for(let j=i;j<i+25*w*3;j+=w*3)original.copy(b,j,j,j+3)}
},'314x206+0+60')
scene(3,'bridge.png',()=>{
// Upright deck locked onto the existing pair of hinge barrels
rect(124,19,80,148,'3d4244')
rect(126,20,76,146,'737977')
rect(130,22,68,144,'a7a69c')
for(let i=0;i<4;i++){
let y=23+i*36;rect(130,y,68,34,i%2?'919595':'a09f97')
rect(130,y,68,1,'c5c6b6');rect(130,y+33,68,1,'616865')
for(let j=0;j<5;j++)for(let k=0;k<7;k++){let x=134+k*9,z=y+4+j*6;rect(x,z+1,6,3,'c3c0b2');rect(x,z,6,3,'424a48');rect(x,z,6,1,'293736')}
}
for(let x of [124,198]){
rect(x,19,6,148,'825320');rect(x+1,19,4,146,'f5a722');rect(x+1,19,1,146,'ffed8b')
for(let y of [21,56,92,128,161]){rect(x,y,6,5,'6a624b');rect(x,y,6,1,'f5d489');rect(x+2,y+2,2,2,'2c3936')}}
rect(126,19,76,2,'ffe6aa')
disk(273,95,4,'1b3735');disk(273,95,3,'27564a')
oval(213,201,19,2,"917766");rect(196,198,32,3,"301e20");rect(197,198,30,1,"a16b48")
oval(205,196,10,3,"572f25");oval(204,195,8,2,"985632");rect(199,194,6,1,"d5935e")
rect(211,191,16,7,"562d21");rect(214,190,12,6,"83452a");oval(220,190,6,2,"b27645");oval(220,190,5,1,"291c1c")
for(let x=208;x<=212;x+=2)line(x,194,x+1,196,"dfb281")
})
scene(4,'trolley.png',()=>{
function copy(cx,cy,width,angle){
let c=Math.cos(angle),s=Math.sin(angle)
for(let j=-width;j<width;j++)for(let i=-width;i<width;i++){
let u=Math.floor((i*c+j*s)*40/width+20),v=Math.floor((-i*s+j*c)*40/width+11)
if(u<0||v<0||u>=42||v>=25)continue
let col='765947'
if(u>=40||v>=23)col='66564a'
else if(v>=21)col='b68854'
else if(u==0||v==0||u==39||v==20)col='e0ba80'
else if(v>=2&&v<=5&&u>2&&u<37)col='ae3023'
else if((v==7||v==9)&&u>3&&u<36)col='47372e'
else if(v>=12&&v<=18&&u>3&&u<23&&(v>15||[8,9,13,18].includes(u)))col='5c4a3b'
else if(v>=12&&v<=18&&u>24&&u<36&&v%2==0)col='6e5845'
else col=v<13?'fff4da':'f1dcb4'
rect(cx+i,cy+j,1,1,col)
}}
copy(131,144,24,.28)
copy(108,164,36,-.31)
copy(134,181,48,.17)
copy(87,197,57,.29)
copy(163,205,44,-.42)
copy(226,202,46,.1)
copy(297,194,38,-.43)
// One edition still in the basket
for(let i=0;i<28;i++){
let y=122-Math.round(i*.13)
rect(31+i,y,1,128-y,'8a6040');rect(31+i,y+1,1,127-y,'ffebc4')
rect(31+i,y+3,1,2,'b03422')
}
line(29,129,65,130,'424039');line(29,128,65,129,'f4d4a8')
})
