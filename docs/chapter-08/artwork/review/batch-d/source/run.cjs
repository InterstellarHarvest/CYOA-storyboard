const {execFileSync:run}=require('child_process'),fs=require('fs')
const glyphs='25755 65656 34443 65556 74647 74644 34553 55755 72227 11152 55655 44447 57555 57575 25552 65644 25573 65655 34216 72222 55557 55552 55575 55255 55222 71247'.split(' ')
const font=['0E11111F111111','1E11111E11111E','0F10101010100F','1E11111111111E','1F10101E10101F','1F10101E101010','0F10101711110F','1111111F111111','0E04040404040E','0702020212120C','11121418141211','1010101010101F','111B1515111111','11191513111111','0E11111111110E','1E11111E101010','0E11111115120D','1E11111E141211','0F10100E01011E','1F040404040404','1111111111110E','11111111110A04','1111111515150A','11110A040A1111','11110A04040404','1F01020408101F']
let w,h,b
function rect(x,y,a,d,c){let col=parseInt(c,16);for(let j=y;j<y+d;j++)for(let i=x;i<x+a;i++)if(i>=0&&i<w&&j>=0&&j<h)b.writeUIntBE(col,(j*w+i)*3,3)}
function label(x,y,str,c,s=1,mini=false){let z=mini?3:5;x-=Math.floor(((z+1)*str.length-1)*s/2);for(let letter of str){let k=letter.charCodeAt(0)-65;if(letter=="!"){rect(x+2*s,y,s,5*s,c);rect(x+2*s,y+6*s,s,s,c)}if(k>=0){let lines=mini?[...glyphs[k]]:font[k].match(/../g);lines.forEach((r,j)=>{for(let i=0;i<z;i++)if(parseInt(r,16)&(1<<(z-i-1)))rect(x+i*s,y+j*s,s,s,c)})}x+=(z+1)*s}}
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
function smallIcon(id,draw){
w=h=96;b=Buffer.alloc(w*h*3)
draw()
let out=Buffer.alloc(4*w*h)
for(let i=0;i<w*h;i++){
 b.copy(out,i*4,i*3,i*3+3)
 if(b.readUIntBE(i*3,3))out[i*4+3]=255
}
run('magick',['-size','96x96','-depth','8','rgba:-','-strip','PNG32:'+id+'.png'],{input:out})
run('magick',[id+'.png','-sample','400%','-strip','PNG32:'+id+'x.png'])
}
function matte(){
// replace exterior only, flood from the four frame edges
let q=[],seen=new Set()
for(let i=0;i<w;i++)q.push(i,w*(h-1)+i)
for(let i=0;i<h;i++)q.push(i*w,i*w+w-1)
while(q.length){
let i=q.pop()
if(seen.has(i)||i<0||i>=w*h)continue
seen.add(i)
let [r,g,z]=b.subarray(3*i,3*i+3)
if(Math.max(r,g,z)-Math.min(r,g,z)>21||r<85)continue
b.writeUIntBE(0xb4aeab,3*i,3)
q.push(i-1,i+1,i-w,i+w)
}}
native(1,'street.png','876x452+126+2',()=>{
rect(183,56,100,20,paper);stamp(233,63,'EVENING BULLETIN',teal)
rect(186,85,94,37,paper)
label(233,88,'HALF A MILLION BEGIN',ink,1,true)
label(233,96,'NEW LIFE OF LEISURE',ink,1,true)
rect(189,104,88,1,ruby)
rect(190,114,40,6,'665144')
for(let x of [196,206,211,222])rect(x,107,2,8,'665144')
for(let i=0;i<3;i++)rect(235,108+i*4,41,2,'705a48')
rect(209,146,29,2,ruby);line(237,137,237,148,'554c43');rect(235,138,5,10,'89796a');rect(235,139,5,2,'e0d4b9')
panel(177,172,114,15,'ffca4a','aa6a21')
label(234,177,'KEEP CLEAR OF DELIVERY ARC',ink,1,true)
rect(245,143,2,4,ink);rect(236,148,4,2,'514638');rect(239,138,2,9,'e3d6bb')
for(let x of [102,135]){disk(x,x==102?66:94,4,'714127');disk(x,x==102?66:94,3,'f7cd79');disk(x,x==102?66:94,1,'514335')}
})
native(2,'street.png','785x448+69+464',()=>{
line(105,173,177,173,'ac8970');line(119,154,125,173,'907763');line(125,173,113,201,'ad9378')
for(let j=0;j<15;j++)rect(128+Math.round(j*.4),157+j,22+j,'c1ab92')
line(128,157,150,157,'95826d');line(128,157,134,171,'95826d')
})
function wheel(x){
let y=163
for(let i=-30;i<=30;i++){
let z=Math.round(Math.sqrt(900-i*i))
if(i>-28&&i<28)rect(x+i,126,1,39,'2c937e')
rect(x+i,y-z,1,z+2,'164a42')
rect(x+i,y-z,1,1,'b4d9b1')
if(Math.abs(i)<28)rect(x+i,y-z+3,1,z,'122320')
}
for(let [r,c] of [[26,'141d20'],[24,'2d3331'],[21,'3a403d'],[17,'212520'],[15,'b3926d'],[14,'ffe7ba'],[12,'c8ad81'],[8,'e8cd9f'],[6,'927451'],[5,'544e45'],[3,'aba186']])disk(x,y,r,c)
for(let i=0;i<6;i++){let a=i*Math.PI/3,xx=x+Math.round(10*Math.cos(a)),yy=y+Math.round(10*Math.sin(a));disk(xx,yy,2,'78684f');rect(xx-1,yy-1,3,2,'373635')}
for(let i=-14;i<=14;i++){let z=Math.round(Math.sqrt(484-i*i));rect(x+i,y-z,1,2,'585c53')}
}
native(3,'street.png','1070x450+28+920',()=>{
panel(95,33,119,34,'fbe6bc','8ad1ab')
label(154,37,'COMBINED HOUSEHOLD',teal)
label(154,47,'REFUSE AND REPAIR SERVICE',teal,1,true)
label(154,55,'NOTHING WASTED',wine)
rect(128,83,22,21,'212829');rect(131,87,17,14,'3a4340')
rect(150,73,19,35,'243c39')
for(let j=0;j<2;j++)for(let i=0;i<2;i++){rect(151+i*9,76+j*14,8,13,'eac08a');rect(151+i*9,86+j*14,8,2,'416136');disk(155+i*9,82+j*14,2,'493c30')}
rect(172,94,15,14,'151e1d');rect(174,103,10,5,'d9c6aa');rect(175,103,8,1,ink)
rect(125,112,22,8,'6b6459');rect(130,114,13,2,'ffedc8')
rect(41,117,38,16,"319581");rect(42,118,35,2,"48aa92");rect(124,109,23,2,"fae4c2");rect(132,114,9,2,"f5e7cc")
wheel(64);wheel(187)
disk(243,58,10,'86521f');disk(243,58,8,'ffbd28');disk(243,58,5,'705636');disk(243,58,3,'f5dcb4')
rect(257,88,9,7,'483e34');rect(258,90,6,2,'ff4932')
rect(265,128,28,18,'fae6bd');rect(278,128,1,18,'b3916b')
for(let y of [132,141]){rect(267,y,9,1,'315638');rect(281,y,10,1,wine)}
line(277,119,278,129,'edbd57')
for(let [x,y,r] of [[244,182,8],[229,189,5],[249,173,6],[252,183,9],[261,188,7],[268,191,5],[247,187,5],[237,189,6],[277,193,4],[252,193,4],[303,190,4]]){disk(x,y,r,'bcc6ce');disk(x,y-1,r-1,'f6f0de');disk(x-1,y-2,2,'ffffff')}
})
native(4,'news.png','1254x711+0+0',()=>{
rect(80,60,403,34,paper)
stamp(282,64,'EVENING BULLETIN',teal,4)
rect(77,114,407,78,paper)
stamp(282,119,'HALF A MILLION BEGIN',ink,3)
stamp(282,148,'NEW LIFE OF LEISURE!',ink,3)
rect(82,173,399,2,'715847')
label(282,180,'OUTPUT AT COMPANY FACILITIES UNCHANGED',ink)
})
native(5,'news.png','1254x526+0+727',()=>{
rect(99,14,276,29,paper);stamp(237,21,'COMPLIMENTARY COPY',teal,2)
rect(450,18,61,28,paper);label(481,29,'SAMPLE',teal)
rect(134,229,291,27,'ffca2d');for(let [i,c] of [...'KEEP CLEAR OF DELIVERY ARC'].entries())label(142+i*11,236,c,ink,2)
})
native(6,'truck.png','1254x625+0+0',()=>{
rect(78,25,413,36,paper);stamp(284,33,'HOUSEHOLD REPAIR EXCHANGE',teal,2)
label(167,87,'DAMAGED ARTICLES',dark);label(167,98,'RECOVERABLE MATERIAL',dark)
label(389,87,'STANDARD REPLACEMENTS',dark);label(389,98,'SUBJECT TO MATERIAL VALUE',dark)
rect(134,237,65,2,"fff1d1")
for(let x of [313,348,382,417]){disk(x,164,7,ink);disk(x,164,4,'d9ac74')}
})
native(7,'truck.png','1254x625+0+628',()=>{
for(let i=0;i<149;i++){
rect(125+i,161-Math.round(i*.04),1,55,paper)
rect(282+i,155+Math.round(i*.04),1,59,paper)}
for(let [i,c] of [..."COLLECT"].entries())stamp(142+i*18,177-Math.round(i*.7),c,"14472d",3)
for(let [i,c] of [..."RETURN TO"].entries())stamp(308+i*12,163+Math.round(i*.5),c,wine,2)
for(let [i,c] of [..."HOUSEHOLD"].entries())stamp(308+i*12,188+Math.round(i*.5),c,wine,2)
rect(397,86,17,2,'f44f23')
})
native(9,'items.png','992x793+0+0',()=>{
matte()
rect(69,76,427,46,'ac3426')
stamp(282,85,'EVENING BULLETIN',paper,4)
stamp(282,154,'HALF A MILLION BEGIN',ink,3)
stamp(282,190,'NEW LIFE OF LEISURE!',ink,3)
rect(67,224,432,2,'774035')
label(282,238,'OUTPUT AT COMPANY FACILITIES UNCHANGED',ink,1)
rect(115,240,40,2,ink);rect(410,240,40,2,ink)
})
native(11,'items.png','992x793+0+793',()=>{
matte()
label(281,138,'STANDARD HOUSEHOLD REPAIR COMPONENT','48542a')
rect(158,149,247,1,'996735')
stamp(281,156,'RUBBER SEALING WASHER',ink,2)
})
smallIcon(8,()=>{
rect(6,19,82,61,'68452d');rect(4,21,83,57,'886245')
rect(5,23,80,53,'e1b584');rect(7,73,79,2,paper)
rect(8,16,82,56,'895a3a');rect(9,17,80,53,'f8e0b9')
rect(11,18,77,50,'fff0cf')
rect(13,21,72,10,ruby);rect(13,32,72,1,ruby)
for(let [x,l] of [[21,23],[48,28]])rect(x,25,l,2,cream)
rect(16,36,65,3,ink);rect(21,41,56,3,ink)
rect(14,47,69,1,'89624a')
rect(15,60,39,5,'5f4938');for(let x of [19,29,34,46])rect(x,51+(x%4),3,10,'5f4938')
for(let j=0;j<4;j++)rect(58,51+j*4,24,2,'544335')
rect(10,67,79,1,'dec49e')
})
smallIcon(10,()=>{
rect(15,13,66,73,'74502c');rect(16,14,64,71,'d99f55')
for(let i=0;i<6;i++){rect(15+i,14-i,66-i*2,1,'f9ce92');rect(17+i,15+i,62-i*2,1,'79441b')}
rect(17,21,62,61,'eabd7d');rect(16,24,64,4,'486431');rect(16,77,64,4,'486431')
rect(23,30,50,9,paper);rect(30,33,36,2,'79562e')
for(let [r,c] of [[18,'a4672c'],[17,'fce1a6'],[16,'ceaa85'],[14,'252125'],[13,'474044'],[9,'18161c'],[7,'c6a27d']])disk(48,58,r,c)
line(32,53,43,42,'fff3cf');line(54,73,64,63,cream)
})
