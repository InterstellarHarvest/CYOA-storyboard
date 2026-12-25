const {execFileSync:run}=require('child_process'),fs=require('fs')
const glyphs='25755 65656 34443 65556 74647 74644 34553 55755 72227 11152 55655 44447 57555 57575 25552 65644 25573 65655 34216 72222 55557 55552 55575 55255 55222 71247'.split(' ')
const font=['0E11111F111111','1E11111E11111E','0F10101010100F','1E11111111111E','1F10101E10101F','1F10101E101010','0F10101711110F','1111111F111111','0E04040404040E','0702020212120C','11121418141211','1010101010101F','111B1515111111','11191513111111','0E11111111110E','1E11111E101010','0E11111115120D','1E11111E141211','0F10100E01011E','1F040404040404','1111111111110E','11111111110A04','1111111515150A','11110A040A1111','11110A04040404','1F01020408101F']
let w,h,b
function rect(x,y,a,d,c){let col=parseInt(c,16);for(let j=y;j<y+d;j++)for(let i=x;i<x+a;i++)if(i>=0&&i<w&&j>=0&&j<h)b.writeUIntBE(col,(j*w+i)*3,3)}
function label(x,y,str,c,s=1,mini=false){let z=mini?3:5;x-=Math.floor(((z+1)*str.length-1)*s/2);for(let letter of str){let k=letter.charCodeAt(0)-65;if(k>=0){let lines=mini?[...glyphs[k]]:font[k].match(/../g);lines.forEach((r,j)=>{for(let i=0;i<z;i++)if(parseInt(r,16)&(1<<(z-i-1)))rect(x+i*s,y+j*s,s,s,c)})}x+=(z+1)*s}}
function line(x,y,X,Y,c){let l=Math.max(Math.abs(X-x),Math.abs(Y-y));for(let i=0;i<=l;i++)rect(Math.round(x+i*(X-x)/l),Math.round(y+i*(Y-y)/l),1,1,c)}
function panel(x,y,u,v,c='18484b',rim='ffe4ac'){rect(x,y,u,v,'233638');rect(x+1,y+1,u-2,v-2,rim);rect(x+2,y+2,u-4,v-4,c)}
function native(id,file,crop,draw){
 w=id>4?564:314;h=id>4?278:206;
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
const cream='ffefce',ink='153937',jade='195452',gold='ffce60'
native(1,'main.png','770x504+2+2',()=>{
// Enamel works board with rolled lip
rect(12,93,88,56,'113d3c')
panel(13,92,88,55,jade)
rect(15,94,84,1,'80bb9c')
for(let x of [17,95])for(let y of [96,141]){rect(x,y,2,2,'092e33');rect(x,y,2,1,cream)}
label(57,100,'PEDESTRIAN',cream)
label(57,112,'IMPROVEMENTS',cream)
rect(29,123,56,1,'63a894')
label(57,129,'IN PROGRESS',gold)
for(let y=84;y<91;y+=2)rect(192,y,12,1,'322b26')
rect(193,101,9,5,'ffda59');rect(197,100,2,1,ink);rect(197,102,2,4,ink);rect(196,106,4,1,ink)
for(let i=0;i<4;i++){rect(227,104+i*3,10,1,'483229');rect(227,105+i*3,10,1,'ffe7ac')}
for(let i=0;i<4;i++){rect(241,81+6*i,55,1,'987157');rect(242,82+6*i,54,1,cream);rect(260,77+6*i,1,5,'865c45')}
rect(208,193,46,4,'9b9482');rect(209,193,44,2,'efb03f')
for(let i=0;i<6;i++)line(211+i*7,194,212+i*7,193,ink)
})
native(2,'main.png','770x504+776+2',()=>{
for(let y=54;y<=70;y++)rect(63,y,11,1,'102e2d')
const walk=['     ##    ','     ##    ','           ','    ###    ','   ####    ','  ### ##   ',' ## #  ### ',' #  ##     ','   ####    ','   #  #    ','  ##  ##   ',' ##    #   ','##     ### ']
walk.forEach((s,j)=>[...s].forEach((v,i)=>{if(v=='#')rect(63+i,56+j,1,1,'69ffc6')}))
for(let y=38;y<57;y+=5){rect(36,y,12,1,'105350');rect(36,y+1,12,1,'98bca0')}
})
native(3,'main.png','770x504+2+510',()=>{
for(let i=0;i<4;i++){let x=238+i*7;line(x,90+2*i,x,154+2*i,'22615a');line(x+1,90+2*i,x+1,154+2*i,'6ba990')}
for(let j=0;j<3;j++)line(239,152-j,262,114-j,'235d54')
line(234,86,263,94,cream);line(235,159,262,167,'94caa6')
rect(236,131,5,4,'382f27');rect(237,131,3,2,'b18c52');rect(237,131,2,1,cream)
line(49,101,116,108,'f0c696');line(49,100,116,107,'604f40')
})
native(4,'main.png','770x504+776+510',()=>{
// An open passage through the second gate
for(let y=58;y<91;y++){let x=y<65?110:109;rect(x,y,12,1,y<66?'567e35':y<79?'235633':y<86?'7fa647':'dac59b')}
rect(110,86,10,1,'f9e1bd');rect(110,89,10,1,'837654')
line(121,57,133,60,cream);line(121,57,121,90,'143c37');line(122,58,122,89,'7bc2a0');line(122,85,133,65,'164946')
panel(199,29,82,64,jade)
label(240,33,'WATER',cream)
label(240,42,'CONSERVATION',cream)
label(240,51,'UNIT',cream)
rect(205,60,70,1,'85b59a')
label(240,62,'DOMESTIC SUPPLY',cream,1,true)
label(240,69,'TEMPORARILY',cream)
label(240,77,'SUSPENDED',cream)
rect(196,84,88,10,'402c29');rect(197,85,86,8,'a63622')
label(240,87,'INSUFFICIENT MOISTURE','fff2bb',1,true)
line(205,95,269,95,'ecffea');line(205,96,187,116,'e0fff7');line(188,116,252,118,'e0fff7')
rect(230,129,16,2,'ffcb58');rect(231,129,14,1,cream)
})
native(5,'focus.png','1250x622+2+2',()=>{
for(let [x,s] of [[124,'REMOVE'],[288,'CLEAN'],[461,'STACK']]){
rect(x-46,39,92,18,'ffda76')
rect(x-46,39,92,2,'ffe291')
rect(x-46,55,92,2,'f6c558')
label(x,41,s,'163938',2)}
rect(145,252,274,20,'ffbf21')
label(282,255,'KEEP OFF LOADING PLATE','173334',2)
for(let x=68;x<=166;x+=24){
rect(x-5,172,10,14,'44392f');rect(x-4,173,8,12,'778086')
rect(x-3,174,6,10,'acb6ba');rect(x-3,174,6,2,'faf1dc')
rect(x-4,184,8,3,'4b5054');rect(x-6,170,12,3,'51575a');rect(x-5,170,10,1,'fff3da')}
for(let j=0;j<30;j++){let dx=Math.floor(j*.85);rect(60-dx,216+j,443+dx*2,1,j<6?"a9adb0":j<21?"9b9fa5":"a6a9ab")}
for(let j=0;j<4;j++)for(let i=0;i<13;i++){
let x=68+i*34-j*7+Math.round(i*j*1.1),y=217+8*j
rect(x,y,16,3,'68696a');rect(x+1,y,14,2,'363d40');rect(x+1,y+3,14,1,'d2cabe')}
})
native(6,'focus.png','1250x622+2+630',()=>{
rect(255,199,214,41,'ffedcb')
label(362,202,'MOISTURE DETECTOR','174445',2)
label(362,224,'PROTECT FROM RAIN','174445',2)
for(let y=60;y<102;y++){
rect(127,y,15,1,y<66?'739237':y<85?'285b34':y<92?'88a73b':'d7bf8f')}
rect(127,92,14,1,'ffebc9');rect(127,97,14,1,'8d7549')
line(142,58,159,62,'d8ffcc');line(142,59,142,102,'163f38');line(143,59,143,102,'71be9c');line(143,93,159,67,'19433c')
line(174,87,443,87,'fafff6');line(244,12,478,12,'cbf9fc')
})
