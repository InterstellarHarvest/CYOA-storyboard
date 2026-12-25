const {execFileSync:run}=require('child_process'),fs=require('fs')
const glyphs='25755 65656 34443 65556 74647 74644 34553 55755 72227 11152 55655 44447 57555 57575 25552 65644 25573 65655 34216 72222 55557 55552 55575 55255 55222 71247'.split(' ')
const font=['0E11111F111111','1E11111E11111E','0F10101010100F','1E11111111111E','1F10101E10101F','1F10101E101010','0F10101711110F','1111111F111111','0E04040404040E','0702020212120C','11121418141211','1010101010101F','111B1515111111','11191513111111','0E11111111110E','1E11111E101010','0E11111115120D','1E11111E141211','0F10100E01011E','1F040404040404','1111111111110E','11111111110A04','1111111515150A','11110A040A1111','11110A04040404','1F01020408101F']
let w,h,b
function rect(x,y,a,d,c){let col=parseInt(c,16);for(let j=y;j<y+d;j++)for(let i=x;i<x+a;i++)if(i>=0&&i<w&&j>=0&&j<h)b.writeUIntBE(col,(j*w+i)*3,3)}
function label(x,y,str,c,s=1,mini=false){let z=mini?3:5;x-=Math.floor(((z+1)*str.length-1)*s/2);for(let letter of str){let k=letter.charCodeAt(0)-65;if(k>=0){let lines=mini?[...glyphs[k]]:font[k].match(/../g);lines.forEach((r,j)=>{for(let i=0;i<z;i++)if(parseInt(r,16)&(1<<(z-i-1)))rect(x+i*s,y+j*s,s,s,c)})}x+=(z+1)*s}}
function line(x,y,X,Y,c){let l=Math.max(Math.abs(X-x),Math.abs(Y-y));for(let i=0;i<=l;i++)rect(Math.round(x+i*(X-x)/l),Math.round(y+i*(Y-y)/l),1,1,c)}
function panel(x,y,u,v,c='18484b',rim='ffe4ac'){rect(x,y,u,v,'233638');rect(x+1,y+1,u-2,v-2,rim);rect(x+2,y+2,u-4,v-4,c)}
function native(id,file,crop,draw){
 w=id==7?565:id>3?564:314;h=id==7?451:id>3?278:206;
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
function exportImage(id){run('magick',['-size',w+'x'+h,'-depth','8','rgb:-','-strip','PNG8:'+id+'.png'],{input:b});run('magick',[id+'.png','-sample','400%','-strip',id+'x.png'])}
function angle(x,y,txt,slant,col,scale=1){
let t=0;for(let l of txt){label(x+t+2*scale,y+Math.round(t*slant),l,col,scale);t+=scale*6}}
function intake(x,y,r){
for(let [d,c] of [[0,'79583f'],[1,'fff2bc'],[2,'978c79'],[3,'111e20'],[5,'303939']])if(d<r)oval(x,y,r-d,r-d,c)
for(let i=0;i<12;i++){let a=i*Math.PI/6;line(x,y,x+Math.round(Math.cos(a)*(r-3)),y+Math.round(Math.sin(a)*(r-3)),'101415')}
oval(x,y,Math.floor(r/4),Math.floor(r/4),'0b1112')}
native(1,'shops.png','935x475+33+3',()=>{
for(let i=0;i<64;i++)rect(48+i,39+Math.round(.14*i),1,15,teal)
angle(62,45,'GROCER',.14,cream)
for(let i=0;i<41;i++)rect(186+i,57+Math.round(.2*i),1,14,'f1dcc0')
angle(186,60,'CHEMIST',.2,teal)
rect(121,96,16,12,'124244')
rect(126,98,6,7,'fff2bf');rect(128,97,2,2,'fff2bf')
intake(129,119,8)
rect(258,74,26,6,'2f221b');rect(259,74,24,1,'663222')
rect(266,98,10,12,cream)
for(let j=0;j<4;j++)rect(268,100+j*2,6,1,teal)
rect(266,148,12,2,'edc794');line(266,147,272,151,wine);line(272,151,277,147,wine)
for(let x=0;x<13;x++){let y=84-Math.floor(x/5);rect(287+x,y,1,46,'762823');rect(287+x,y+1,1,43,'f5d39e');rect(287+x,y+49,1,8,'ecc288');rect(287+x,y+59,1,6,'f6d198')}
for(let y of [91,95,99,108,111,114,117])line(289,y,297,y-1,teal)
line(289,104,297,103,'a35534');line(289,145,297,144,'361c19');line(289,146,297,145,'361c19');rect(282,93,2,2,'ffb623')
for(let x of [287,299]){rect(x,85,1,42,"8e3823");rect(x,133,1,7,"973a1d");rect(x,143,1,6,"883019")}
line(289,135,297,134,"80532e");line(289,138,297,137,"80532e")
})
native(2,'shops.png','1008x475+24+485',()=>{
panel(23,47,222,34,'103e40');label(130,51,'SHOP WITHOUT CASH',cream,2);rect(234,51,2,9,cream);rect(234,63,2,2,cream);label(134,69,'CHARGED TO YOUR HOUSEHOLD ACCOUNT',cream)
rect(256,59,43,25,teal);label(278,62,'BOTTLE',cream);label(278,73,'RETURN',cream)
intake(277,121,26)
for(let i=0;i<3;i++)for(let j=0;j<8;j++){rect(39+j*5-i*2,168+5*i,4,4,'654934');rect(39+j*5-i*2,168+5*i,4,3,'ffe4ad')}
for(let y of [115,159]){rect(45,y,191,1,'ead4a3');rect(45,y+3,191,1,'806d55')}
})
native(3,'shops.png','952x475+92+968',()=>{

})
const ink='332719'
native(4,'devices.png','1254x627+0+0',()=>{
rect(322,21,168,63,'064548')
label(406,27,'BOTTLE',cream,3);label(406,56,'RETURN',cream,3)
rect(310,104,193,49,'fae4bf')
label(405,109,'RETURNABLE',teal,2);label(405,132,'CONTAINERS ONLY',teal,2)
rect(312,170,189,71,'ffce23')
label(406,176,'KEEP CLEAR OF',teal,2);label(406,198,'INTAKE DURING',teal,2);label(406,220,'COLLECTION',teal,2)
rect(140,149,90,2,'b2bab5');rect(145,154,80,1,'232528')
for(let x of [142,223]){rect(x,99,4,36,'6b6964');rect(x,104,4,5,'e4d2af')}
exportImage('4empty')
oval(201,146,17,4,'182023');oval(199,145,15,5,'81400f');oval(199,143,15,5,'ffce55')
oval(199,143,12,4,'d7891c');oval(199,143,4,2,'673705');oval(199,144,4,1,'34383b')
line(189,140,196,139,'fff5b5');rect(187,146,3,2,'fff29a')
})
native(5,'devices.png','1254x627+0+627',()=>{
rect(326,54,104,62,'fae2bd')
for(let [i,t] of ['MUNICIPAL','POSTAL','SERVICE'].entries())label(378,57+i*20,t,teal,2)
rect(323,125,112,43,'fae2bd')
for(let [i,t] of ['AUTOMATIC','FORWARDING AND','DELIVERY INQUIRIES'].entries())label(378,128+i*14,t,teal)
rect(339,198,79,25,'edbc69');label(378,200,'FOR OFFICIAL',ink);label(378,212,'REQUESTS',ink)
rect(174,221,78,10,'91231e')
rect(202,101,22,2,teal);rect(202,107,25,2,teal);rect(202,113,25,2,teal);rect(202,119,21,2,teal);rect(202,125,16,2,teal)
rect(197,96,33,32,cream);for(let j=0;j<5;j++)rect(202,101+j*5,j===4?15:23,2,teal)
})
native(7,'brass.png','1402x1122+0+0',()=>{
// Register the disc to the inventory matte.
let src=Buffer.from(b)
rect(0,0,w,h,'b4aeab')
for(let y=0;y<h;y++)for(let x=0;x<w;x++){
let p=(y*w+x)*3
if(src[p]>src[p+2]&&src[p]>src[p+1]&&Math.hypot(x-277,y-216)>38&&Math.hypot(x-275,y-219)<198)src.copy(b,p+6*3+7*w*3,p,p+3)}
oval(283,224,39,39,'b4aeab')
for(let [txt,y,s] of [['LOCAL SERVICES',117,2],['ONE OPERATION',294,2],['NO CASH VALUE',331,2]]){
label(283,y+2,txt,'ffcf67',s)
label(283,y-1,txt,'733709',s)
label(283,y,txt,'90460d',s)}
for(let y of [143,320]){rect(209,y,147,2,'ae5e17');rect(209,y+2,147,1,'ffdb76')}
})
// Pixel-grid inventory icon, with a cutout at its actual center.
w=h=96;b=Buffer.alloc(w*h*3,0)
let alpha=Buffer.alloc(96*96)
for(let y=0;y<96;y++)for(let x=0;x<96;x++){
let r=Math.hypot(x-47.5,y-46),t=(x+y),d=Math.hypot(x-47.5,y-48)
if(d>43||r<9)continue
let c=r>42?'663310':r>40?'a65711':r>39?'fff5ac':r>36?'efac31':r>34?'92450a':r<10?'723909':r<13?'ffd35b':r<14?'ab600c':'dc9120'
if(t<75&&r>35&&r<42)c=t<54?'fff1a4':'ffcb44'
if(t>118&&r>35&&r<40)c='b46716'
if(r>14&&r<34&&t<78)c='efaa31'
alpha[y*w+x]=255;rect(x,y,1,1,c)}
for(let x of [22,73])for(let i=-6;i<=6;i++){let v=Math.floor(5*(1-Math.pow(Math.abs(i)/6,.45)));rect(x-v,47+i,2*v+1,1,'7d3907');rect(x-v,46+i,2*v+1,1,'ffdd77')}
for(let y of [28,64]){rect(30,y,36,2,'a96117');rect(30,y+2,36,1,'ffe38b')}
let rgba=Buffer.alloc(96*96*4)
alpha.forEach((a,i)=>{b.copy(rgba,i*4,3*i,3*i+3);rgba[i*4+3]=a})
run('magick',['-size','96x96','-depth','8','rgba:-','-strip','PNG32:6.png'],{input:rgba})
run('magick',['6.png','-sample','400%','-strip','PNG32:6x.png'])
