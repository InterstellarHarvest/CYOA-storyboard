const {execFileSync:run}=require('child_process'),fs=require('fs')
const glyphs='25755 65656 34443 65556 74647 74644 34553 55755 72227 11152 55655 44447 57555 57575 25552 65644 25573 65655 34216 72222 55557 55552 55575 55255 55222 71247'.split(' ')
const font=['0E11111F111111','1E11111E11111E','0F10101010100F','1E11111111111E','1F10101E10101F','1F10101E101010','0F10101711110F','1111111F111111','0E04040404040E','0702020212120C','11121418141211','1010101010101F','111B1515111111','11191513111111','0E11111111110E','1E11111E101010','0E11111115120D','1E11111E141211','0F10100E01011E','1F040404040404','1111111111110E','11111111110A04','1111111515150A','11110A040A1111','11110A04040404','1F01020408101F']
let w,h,b
function rect(x,y,a,d,c){let col=parseInt(c,16);for(let j=y;j<y+d;j++)for(let i=x;i<x+a;i++)if(i>=0&&i<w&&j>=0&&j<h)b.writeUIntBE(col,(j*w+i)*3,3)}
function label(x,y,str,c,s=1,mini=false){let z=mini?3:5;x-=Math.floor(((z+1)*str.length-1)*s/2);for(let letter of str){let k=letter.charCodeAt(0)-65;if(letter=="-")rect(x,y+3*s,5*s,s,c);if(letter=="!"){rect(x+2*s,y,s,5*s,c);rect(x+2*s,y+6*s,s,s,c)}if(k>=0){let lines=mini?[...glyphs[k]]:font[k].match(/../g);lines.forEach((r,j)=>{for(let i=0;i<z;i++)if(parseInt(r,16)&(1<<(z-i-1)))rect(x+i*s,y+j*s,s,s,c)})}x+=(z+1)*s}}
function line(x,y,X,Y,c){let l=Math.max(Math.abs(X-x),Math.abs(Y-y));for(let i=0;i<=l;i++)rect(Math.round(x+i*(X-x)/l),Math.round(y+i*(Y-y)/l),1,1,c)}
function panel(x,y,u,v,c='18484b',rim='ffe4ac'){rect(x,y,u,v,'233638');rect(x+1,y+1,u-2,v-2,rim);rect(x+2,y+2,u-4,v-4,c)}
function native(id,file,crop,draw){
 w=id>=8?565:id>3?564:314;h=id>=8?451:id>3?278:206;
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
 run('magick',[id+'.png','-sample','400%','-strip',id+'x.png'])
}
const cream='fff0ce',teal='144548',wine='79251c',sun='ffda69'
function sign(x,y,width,txt,c=teal,fg=cream){panel(x,y,width,15,c);label(x+Math.floor(width/2),y+4,txt,fg)}
function oval(cx,cy,rx,ry,c){for(let y=-ry;y<=ry;y++){let r=Math.round(rx*Math.sqrt(1-y*y/ry/ry));rect(cx-r,cy+y,2*r+1,1,c)}}
const dark='182f34',mint='78c9b1',brass='cf8e38',red='b63c29'
function disk(x,y,r,c){oval(x,y,r,r,c)}
const ink='262c30',paper='ffedc8',ruby='a9281c',grey='b4aeab'
function stamp(x,y,t,c,s=1){label(x,y,t,c,s);if(s>=2)label(x+1,y,t,c,s)}
native(1,'street.png','883x584+2+3',()=>{
// Crossarms and front path edge.
for(let [x,y] of [[220,45],[290,24]]){
rect(x-8,y,17,1,'533939');rect(x-8,y-1,17,1,'b06b49')
for(let i of [-7,6])rect(x+i,y-2,2,2,'50343c')}
line(133,135,158,135,'b4876f')
line(86,200,94,190,'956864')
})
native(2,'street.png','883x584+2+594',()=>{
// Continue the telephone lines across the open sky behind the lamp.
for(let [y,end] of [[33,263],[41,282],[48,302]]){
for(let x=231;x<=end;x++){let t=(x-225)/(end-225),v=Math.round(y*(1-t)+t*(1-t)*6)
if((x<=237&&v<18)||(x>=248&&x<=286&&v>=26&&v<=39))continue
rect(x,v,1,1,'423351')}}
rect(128,64,12,1,'57394c');rect(192,44,17,1,'503046')
line(249,36,251,35,'423351')
// Top identification plate and two faceplates on the lower housing.
rect(222,73,12,87,'203b44');rect(226,74,4,77,'427068')
for(let i=0;i<5;i++){
rect(186+i,83-i,96,71,'1b3941')
}
rect(191,82,91,69,'13343a');rect(193,80,87,69,'416b66')
rect(194,81,85,67,'1d5051');rect(195,81,83,1,'91aaa0')
panel(189,54,95,44,"153e44","e6bd85")
label(236,58,"ON-DEMAND",cream)
label(236,67,"STREET LIGHTING",cream)
rect(195,76,83,1,"9a8663")
label(236,79,"LIGHT ONLY",sun)
label(236,88,"WHERE NEEDED",sun)
function plate(x,y,w,h){panel(x,y,w,h,"e4bd8c","a27957")}
plate(196,100,44,23)
label(218,103,'KEEP LEVER',dark,1,true)
label(218,109,'DEPRESSED',dark,1,true)
rect(205,117,26,1,'a36b45')
plate(196,125,44,16)
label(218,127,'ONE',dark,1,true);label(218,133,'MINUTE',dark,1,true)
rect(254,112,11,14,'101e29');rect(257,120,5,6,'696074')
for(let y=114;y<120;y+=2)line(257,y,262,y-1,'b2a19e')
for(let j=0;j<6;j++)rect(254+j,105+j,11-2*j,1,'ffcd55')
rect(257,99,5,7,'ffde77');rect(258,100,3,6,'fff2aa')
rect(246,126,26,7,'122c3b');rect(247,125,24,6,'8a242c')
rect(247,125,24,4,'df4135');rect(248,125,21,1,'ff8e6c')
for(let x of [243,273]){
rect(x,128,4,14,'172333');rect(x+1,129,2,12,'8a8294')
rect(x+1,132,2,5,'f9e4cf')}
rect(245,136,30,3,'838092');rect(246,136,28,1,'fce5c5')
for(let x of [195,277])rect(x,144,2,2,'d6b9a4')
})
native(3,'street.png','883x584+2+1185',()=>{
// Flush brass mail flap and round knob, no credential device or key shown.
rect(147,125,21,7,'492832');rect(148,126,19,5,'954a2c')
rect(148,126,19,1,'f8ba58');rect(149,128,16,1,'67342c')
rect(150,127,6,1,'dfa245');rect(150,130,4,1,'c28036')
disk(177,115,3,'431d22');disk(177,114,2,'bc732a')
rect(176,113,2,2,'ecaa42');rect(176,113,1,1,'ffec94')
})
native(4,'control.png','1786x880+0+0',()=>{
rect(84,39,177,105,'f7d4a1')
for(let [i,t] of ['KEEP LEVER','DEPRESSED FOR','DURATION OF','JOURNEY'].entries())stamp(172,46+i*25,t,teal,2)
rect(84,169,172,50,"f4cc97")
for(let [i,t] of ["AUTOMATIC","CUT-OFF AFTER","ONE MINUTE"].entries())label(169,170+i*17,t,dark,2)
rect(381,76,22,28,"181826")
for(let i=0;i<5;i++){
line(383,81+5*i,401,79+5*i,'726975');line(385,80+5*i,398,78+5*i,'f2d8c0')}
rect(329,159,124,2,'ff7462')
rect(322,208,148,2,'fff0c9')
})
