const {execFileSync:run}=require('child_process'),fs=require('fs')
const glyphs='25755 65656 34443 65556 74647 74644 34553 55755 72227 11152 55655 44447 57555 57575 25552 65644 25573 65655 34216 72222 55557 55552 55575 55255 55222 71247'.split(' ')
const font=['0E11111F111111','1E11111E11111E','0F10101010100F','1E11111111111E','1F10101E10101F','1F10101E101010','0F10101711110F','1111111F111111','0E04040404040E','0702020212120C','11121418141211','1010101010101F','111B1515111111','11191513111111','0E11111111110E','1E11111E101010','0E11111115120D','1E11111E141211','0F10100E01011E','1F040404040404','1111111111110E','11111111110A04','1111111515150A','11110A040A1111','11110A04040404','1F01020408101F']
let w,h,b
function rect(x,y,a,d,c){let col=parseInt(c,16);for(let j=y;j<y+d;j++)for(let i=x;i<x+a;i++)if(i>=0&&i<w&&j>=0&&j<h)b.writeUIntBE(col,(j*w+i)*3,3)}
function label(x,y,str,c,s=1,mini=false){let z=mini?3:5;x-=Math.floor(((z+1)*str.length-1)*s/2);for(let letter of str){let k=letter.charCodeAt(0)-65;if(k>=0){let lines=mini?[...glyphs[k]]:font[k].match(/../g);lines.forEach((r,j)=>{for(let i=0;i<z;i++)if(parseInt(r,16)&(1<<(z-i-1)))rect(x+i*s,y+j*s,s,s,c)})}x+=(z+1)*s}}
function line(x,y,X,Y,c){let l=Math.max(Math.abs(X-x),Math.abs(Y-y));for(let i=0;i<=l;i++)rect(Math.round(x+i*(X-x)/l),Math.round(y+i*(Y-y)/l),1,1,c)}
function panel(x,y,u,v,c='18484b',rim='ffe4ac'){rect(x,y,u,v,'233638');rect(x+1,y+1,u-2,v-2,rim);rect(x+2,y+2,u-4,v-4,c)}
function native(id,file,crop,draw){
 w=id==7?565:id>4?564:314;h=id==7?451:id>4?278:206;
 let m=['magick',file,'-crop',crop,'+repage','-alpha','off','-depth','8']
 const mag=(...a)=>run(m[0],[...m.slice(1),...a],{maxBuffer:20000000})
 let pal=mag('-filter','Box','-resize',w+'x'+h+'!','+dither','-colors',id>4?'112':'76','-unique-colors','rgb:-')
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
function dial(x,y,r,theta){
const R=Math.round
function ray(a,u,v,c){line(R(x+Math.sin(a)*u),R(y-Math.cos(a)*u),R(x+Math.sin(a)*v),R(y-Math.cos(a)*v),c)}
for(let i=0;i<r;i++){
let v=i/r;disk(x,y,r-i,v<.03?dark:v<.07?'f7e8b8':v<.12?'a88257':v<.16?'42392f':'fbe9c2')
if(v>=.16)break}
for(let a=-1.34;a<1.34;a+=.006)ray(a,.56*r,.74*r,Math.abs(a)<.56?'379151':Math.abs(a)<1.03?'f0b439':'ce5134')
if(r>14)for(let i=-8;i<=8;i++)ray(i*.16,r*(i%2?.64:.54),r*.73,dark)
for(let j=-Math.floor(r/24);j<=Math.floor(r/24);j++)ray(theta+j*.026,-.16*r,.74*r,dark)
disk(x,y,Math.max(1,R(r*.12)),dark)
if(r>14)disk(x,y,R(r*.065),brass)
}
function arrow(x,y,l,c,d=1){line(x,y,x+l*d,y,c);line(x,y-1,x+l*d,y-1,c);for(let i=0;i<6;i++)rect(x+(l-i)*d,y-i,1,2*i+1,c)}
function lamp(x,y){disk(x,y,6,dark);disk(x,y,5,'b9a778');disk(x,y,4,'19824c');disk(x,y,3,'68fc78');rect(x-2,y-2,3,2,'f6ffb8')}
native(1,'street.png','764x508+2+2',()=>{
panel(14,49,103,52,teal)
label(65,54,'MUNICIPAL',cream)
label(65,64,'SERVICE CROSSING',cream)
rect(21,74,89,1,mint)
for(let [i,t] of ['PEDESTRIAN PRIORITY','EXCEPT DURING','SERVICE OPERATIONS'].entries())label(65,77+i*7,t,sun,1,true)
rect(43,104,43,20,'ffe8be')
label(65,105,'FIXED',teal);label(65,115,'FOOTWAY',teal)
arrow(39,114,12,teal,-1)
rect(256,112,16,4,'181d19')
rect(284,111,9,10,'71807b');rect(285,112,8,8,'142225');rect(285,112,8,2,'061519')
lamp(273,95)
rect(142,171,45,7,'ffe4b0');label(164,172,'PLEASE WALK',dark,1,true)
})
native(2,'street.png','764x508+770+2',()=>{
for(let [i,[x,y,r]] of [[219,110,9],[233,115,10],[249,121,11],[269,127,13]].entries()){
oval(x,y,r-3,r+2,dark);oval(x,y,r-4,r,'e9cc9e');for(let j=-3;j<=3;j++)rect(x+j,y-r+2+Math.round(Math.abs(j)/2),1,3,'258253')
line(x,y+1,x+[-1,1,0,2][i],y-r+3,dark);disk(x,y+1,1,dark)}
line(191,145,201,153,cream);line(197,153,201,153,cream);line(201,149,201,153,cream)
// C02: separate the recessed yellow conduit and the elevated pedestrian guard.
// Raised rail runs past the camera. Its uprights sit on pavement, in front of all pipes.
for(const [x,y,base,a] of [[101,94,115,2],[108,96,129,3],[122,102,154,4],[144,112,193,6],[182,129,261,7],[245,157,381,9]]){
 const u=x-Math.floor(a/2)
 rect(u-1,base,a+2,2,'745023')
 rect(u,y,a,base-y+1,'a36a21')
 rect(u+1,y,Math.ceil(a*.68),base-y,'f6be3d')
 rect(u+a-1,y,1,base-y,'fff0ad')
 rect(u+a-2,y,1,base-y,"ffdb71");rect(u+1,y,1,base-y,"d6952a");rect(u,y,a,Math.max(2,Math.floor(a*.65)),'905720')
 rect(u-1,base-1,a+2,2,'ffc74c')
}
for(let x=100;x<314;x++){
 const y=Math.round(93+(x-101)*.445),r=Math.round(1.7+(x-100)*.018)
 for(let j=-r;j<=r;j++){
 let color=j<-r*.55?'fff6d7':j<0?'ffe8b2':j<r*.43?'b8c3a5':j<r*.75?'356359':'153935'
 rect(x,y+j,1,1,color)}
}
})
function happy(x,y){
let g='6be39d'
disk(x,y,8,g);disk(x,y,7,'103d35')
for(let a of [-3,3])rect(x+a,y-3,1,2,g)
rect(x-2,y+3,5,1,g);rect(x-3,y+2,1,1,g);rect(x+3,y+2,1,1,g)
rect(x,y+8,1,11,g);line(x-7,y+15,x,y+10,g);line(x,y+10,x+7,y+15,g)
line(x,y+18,x-6,y+26,g);line(x,y+18,x+6,y+26,g)
for(let i=0;i<2;i++){line(x+12,y+6+i,x+29,y-8+i,g);line(x+29,y-8+i,x+46,y+6+i,g)}
rect(x+38,y-6,3,6,g)
rect(x+16,y+4,2,19,g);rect(x+41,y+4,2,19,g);rect(x+16,y+22,27,2,g)
for(let a of [22,33]){rect(x+a,y+7,5,1,g);rect(x+a,y+8,1,3,g);rect(x+a+4,y+8,1,3,g)}
line(x+24,y+14,x+27,y+17,g);rect(x+27,y+17,5,1,g);line(x+32,y+17,x+35,y+14,g)
}
native(3,'street.png','764x508+2+514',()=>{
rect(65,87,40,9,'fff1bd')
label(85,89,'WELCOME',teal,1,true)
rect(64,86,42,11,'fff1bd')
label(85,86,'WELCOME',teal,1,true);label(85,92,'HOME',teal,1,true)
rect(69,106,19,18,'113932')
let g='78cf96'
disk(73,111,2,g);line(73,113,73,117,g);line(70,115,76,115,g);line(73,117,71,120,g);line(73,117,75,120,g)
line(77,114,82,109,g);line(82,109,87,114,g)
rect(78,114,9,6,g);rect(79,114,7,5,teal)
})
native(4,'street.png','764x508+770+514',()=>{
rect(104,29,138,16,'ffe9a7');[...'WELCOME HOME'].forEach((c,i)=>label(112+i*11,30,c,teal,2))
rect(113,71,63,40,'0e362f');happy(127,83)
rect(107,51,135,7,teal);label(174,52,'RESIDENTIAL RETURN RECORD',cream,1,true)
rect(104,131,120,3,'fff0ce');for(let i=0;i<3;i++){rect(105-i*2,133+i*6,120,6,'65533c');for(let j=0;j<10;j++){let x=106+j*12-i*2,y=133+i*6;rect(x,y,10,5,'c39e6d');rect(x,y,10,3,cream);rect(x,y,1,4,'fff9df')}}
rect(126,151,58,6,'9d7d57');rect(126,151,58,4,cream)
line(205,112,238,112,'fff29b')
})
native(5,'devices.png','1254x626+0+0',()=>{
const face='ffebbc',plate='ffeabb'
rect(226,48,110,17,face);label(281,50,'AUTOMATIC',dark,2)
rect(193,85,70,16,face);label(227,89,'SERVICE',dark)
rect(311,91,76,15,face);label(349,94,'PEDESTRIAN',dark)
for(let [r,c] of [[13,dark],[11,'9eab9a'],[9,'214238'],[8,'197547'],[6,'6be76d']])disk(282,110,r,c)
rect(278,105,5,3,'e9ffc7')
rect(140,200,130,48,plate);rect(302,200,123,48,plate)
for(let [x,t] of [[204,['MANUAL PEDESTRIAN','OPERATION','ONE SERVICE TOKEN']],[363,['SELECTOR HANDLE','REMOVED FOR','YOUR SAFETY']]]){
for(let [i,lineText] of t.entries())label(x,204+i*16,lineText,i===2?wine:dark)
}
rect(179,159,60,9,'0c1c18');rect(180,158,58,1,'6d4911')
rect(342,150,28,25,'0e1a20');rect(344,152,24,22,'16252b')
line(337,145,343,151,'061214');line(374,145,368,151,'061214')
})
native(6,'devices.png','1254x626+0+628',()=>{
for(let [i,x] of [106,223,340,457].entries()){
let y=81
dial(x,y,42,[-.17,.08,.24,-.1][i])
rect(x-21,96,43,11,'22563e');label(x,98,'NORMAL',cream)
rect(x-43,134,86,29,'ffe9ba')
if(i<2){label(x,145,i?'COLD WATER':'HOT WATER',dark)}
else{label(x,138,i===2?'PUBLIC':'DOMESTIC',dark);label(x,151,'CONVENIENCES',dark)}
}
for(let y=229;y<=249;y++)for(let x=253;x<=320;x++)b.copy(b,3*(w*y+x),3*(w*y+245),3*(w*y+245)+3)
rect(257,238,43,4,cream);for(let i=0;i<15;i++){let dy=Math.round(i*.57);rect(314-i,239-dy,1,2*dy+1,cream)}
})
