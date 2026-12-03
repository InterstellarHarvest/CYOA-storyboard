(function edit(T,a){
const {set,px,clone,diff}=T;const C=s=>s.split(",").map(Number).concat(255);
const L={black:C("16,23,22"),deep:C("25,38,36"),green:C("41,58,54"),mid:C("45,64,58"),light:C("95,126,108"),jade:C("167,191,170"),tan:C("161,137,115"),stone:C("190,165,140"),pale:C("224,195,163"),cream:C("242,230,194"),dark:C("79,78,71"),brown:C("106,73,52"),gold:C("219,168,85"),gray:C("145,129,110")};
const B={black:C("25,36,44"),dark:C("31,42,50"),blue:C("79,93,108"),mid:C("81,94,110"),slate:C("64,75,88"),light:C("103,114,125"),floor:C("89,99,114"),floor2:C("89,100,115"),steel:C("118,134,136"),green:C("68,97,82"),greenDark:C("49,67,71"),cream:C("236,217,185"),gold:C("206,151,72"),goldLight:C("239,194,127"),goldDark:C("146,109,60"),bronze:C("114,86,57"),wall:C("177,160,146"),grn:C("69,95,85"),ink:C("35,45,53")};
function rect(im,x,y,x2,y2,c){for(let j=y;j<=y2;j++)for(let i=x;i<=x2;i++)set(im,i,j,c)}
function line(im,x,y,x2,y2,c){let dx=Math.abs(x2-x),dy=-Math.abs(y2-y),sx=x<x2?1:-1,sy=y<y2?1:-1,e=dx+dy;while(true){set(im,x,y,c);if(x===x2&&y===y2)break;let p=2*e;if(p>=dy){e+=dy;x+=sx}if(p<=dx){e+=dx;y+=sy}}}
function poly(im,p,c){let minx=Math.min(...p.map(v=>v[0])),maxx=Math.max(...p.map(v=>v[0])),miny=Math.min(...p.map(v=>v[1])),maxy=Math.max(...p.map(v=>v[1]));for(let y=miny;y<=maxy;y++)for(let x=minx;x<=maxx;x++){let inside=false;for(let i=0,j=p.length-1;i<p.length;j=i++){let [xi,yi]=p[i],[xj,yj]=p[j];if((yi>y)!==(yj>y)&&x<(xj-xi)*(y-yi)/(yj-yi)+xi)inside=!inside}if(inside)set(im,x,y,c)}for(let i=0;i<p.length;i++)line(im,...p[i],...p[(i+1)%p.length],c)}
let lobby=clone(a[6]);for(let x of [155,192]){ // existing outer jamb retained
 rect(lobby,x,91,x+24,142,L.deep);
 poly(lobby,[[x,91],[x+5,97],[x+5,134],[x,142]],L.black);
 poly(lobby,[[x+24,91],[x+19,97],[x+19,134],[x+24,142]],L.mid);
 poly(lobby,[[x,91],[x+24,91],[x+19,97],[x+5,97]],L.dark);
 rect(lobby,x+5,97,x+19,133,L.mid);
 rect(lobby,x+6,99,x+18,106,L.tan);
 rect(lobby,x+6,105,x+18,106,L.stone);
 rect(lobby,x+6,107,x+18,132,L.deep);
 rect(lobby,x+7,108,x+17,131,L.green);
 rect(lobby,x+7,108,x+17,110,L.light);
 rect(lobby,x+7,111,x+17,111,L.jade);
 rect(lobby,x+8,113,x+16,126,L.mid);
 rect(lobby,x+9,114,x+15,125,L.green);
 rect(lobby,x+8,121,x+9,122,L.gold);
 rect(lobby,x+7,129,x+17,132,L.deep);
 poly(lobby,[[x+5,133],[x+19,133],[x+24,142],[x,142]],L.gray);
 line(lobby,x+2,139,x+22,139,L.tan);line(lobby,x+12,133,x+12,142,L.dark);
 line(lobby,x+1,142,x+23,142,L.stone);
}
const pal=[];let seen=new Set;for(let i=0;i<a[6].rgba.length;i+=4){let c=Array.from(a[6].rgba.subarray(i,i+4)),k=c.join();if(!seen.has(k)){seen.add(k);pal.push(c)}}const cache=new Map;function near(c){let k=c.join();if(!cache.has(k)){let d=Infinity,p;for(let v of pal){let q=(c[0]-v[0])**2+(c[1]-v[1])**2+(c[2]-v[2])**2;if(q<d){d=q;p=v}}cache.set(k,p)}return cache.get(k)}
function booth(old){let im=clone(lobby),d=diff(a[0],old);for(let y=d.box[1];y<=d.box[3];y++)for(let x=d.box[0];x<=d.box[2];x++){if(px(d.mask,x,y)[0]===0)continue;let c=px(old,x,y); // use exact source silhouette; blend the old cast shadow into the approved rug colors only
 if(y>=196&&(c[0]>c[1]*1.14&&c[0]>c[2]*1.05)){let p=px(lobby,x,y);c=[p[0]*.69,p[1]*.69,p[2]*.69,255]}set(im,x,y,near(c))}return im}
let open=booth(a[1]),packed=booth(a[2]);
let relief=clone(a[7]); // preserve the dial arc; erase only the old needle and redraw toward green
for(let y=28;y<=39;y++)for(let x=61;x<=72;x++){let c=px(relief,x,y);if(c[0]<180&&c[1]<160&&c[2]<130&&!(x>=69&&y<30))set(relief,x,y,B.cream)}
line(relief,62,37,49,26,B.dark);line(relief,61,37,50,27,B.dark);rect(relief,61,36,63,38,B.bronze);set(relief,62,37,B.goldDark);
 // Open the locked passage, using the same jamb and slab silhouette; dark interior beyond.
poly(relief,[[114,65],[148,69],[148,158],[114,167]],B.dark);
poly(relief,[[115,66],[120,71],[120,155],[115,165]],B.slate);
poly(relief,[[120,72],[143,75],[143,151],[120,156]],B.blue);
rect(relief,122,80,140,87,B.dark);rect(relief,123,81,139,86,B.bronze);
line(relief,125,82,137,82,B.cream);line(relief,126,84,136,84,B.goldLight);
rect(relief,123,89,140,150,B.slate);
rect(relief,125,93,138,144,B.dark);rect(relief,126,94,137,143,B.blue);
rect(relief,126,94,137,96,B.mid);rect(relief,135,119,137,120,B.gold);
poly(relief,[[120,151],[143,147],[148,158],[114,167]],B.floor);
line(relief,116,165,148,157,B.light);
 // Slab swung right, hinging at the original right jamb, retaining barred vent and handle.
poly(relief,[[148,68],[158,73],[158,164],[148,158]],B.dark);
poly(relief,[[149,70],[156,74],[156,161],[149,157]],B.blue);
poly(relief,[[150,79],[155,82],[155,107],[150,105]],B.black);
for(let x=151;x<=154;x+=2)line(relief,x,81+(x-151)/2|0,x,105,B.light);
line(relief,150,91,155,94,B.steel);line(relief,150,101,155,104,B.steel);
rect(relief,149,119,151,120,B.gold);line(relief,150,138,155,140,B.dark);line(relief,150,142,155,144,B.light);
 // Remove remaining chain/lock pixels at jamb ends only.
rect(relief,113,104,115,110,B.dark);rect(relief,147,104,149,110,B.blue);
let staff=clone(a[7]); // gate opens, boiler and vertical posts remain fixed.
rect(staff,179,106,217,148,B.greenDark);
rect(staff,179,106,217,117,B.green);
rect(staff,179,118,217,121,B.dark);
poly(staff,[[179,122],[217,122],[217,148],[179,148]],B.floor);
poly(staff,[[179,122],[190,122],[186,148],[179,148]],B.slate);
poly(staff,[[205,122],[217,122],[217,148],[209,148]],B.floor2);
line(staff,190,122,186,148,B.dark);line(staff,205,122,209,148,B.mid);line(staff,179,147,217,147,B.light);
 // Gate leaf swung toward the right-side walkway, with perspective and the existing brass posts.
poly(staff,[[219,108],[239,118],[239,151],[219,147]],B.dark);
for(let [x,y] of [[221,110],[225,112],[229,114],[233,116],[237,118]]){let bottom=147+Math.round((x-219)/5);line(staff,x,y,x,bottom,B.goldDark);if(x<239)line(staff,x+1,y+1,x+1,bottom,B.gold)}
line(staff,219,108,239,118,B.goldLight);line(staff,219,109,239,119,B.gold);line(staff,219,147,239,151,B.gold);line(staff,219,146,239,150,B.goldLight);
rect(staff,238,118,240,151,B.goldDark);line(staff,239,119,239,150,B.goldLight);rect(staff,236,133,239,135,B.gold);set(staff,237,134,B.bronze);
let hold=clone(staff); // historical tag location, readable at 4x
line(hold,64,132,61,137,B.cream);line(hold,64,132,70,137,B.cream);rect(hold,51,137,81,155,B.bronze);rect(hold,52,138,80,154,B.cream);
const font={D:["110","101","101","101","110"],O:["111","101","101","101","111"],N:["101","111","111","111","101"],T:["111","010","010","010","010"],P:["110","101","110","100","100"],E:["111","100","110","100","111"],R:["110","101","110","101","101"],A:["010","101","111","101","101"]};function word(im,str,x,y){for(let k=0;k<str.length;k++){let glyph=font[str[k]];if(!glyph)continue;for(let j=0;j<5;j++)for(let i=0;i<3;i++)if(glyph[j][i]==="1")set(im,x+k*4+i,y+j,B.dark)}}
word(hold,"DO NOT",55,140);word(hold,"OPERATE",53,147);set(hold,66,138,B.bronze);
return [lobby,open,packed,relief,hold,staff];
})
