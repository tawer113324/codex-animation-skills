// A rooftop cook discovers a new way to serve breakfast.
const SHOTS = [{ start: 0, end: 5, tr: 'cut', draw: breakfast }];
const ink = '#352332', gold = '#ffb338', syrup = '#bf4917';

function terrace(c,t) {
  const sky=c.createLinearGradient(0,0,0,1370);
  sky.addColorStop(0,'#2da3ea'); sky.addColorStop(.71,'#91eafb'); sky.addColorStop(1,'#ffecba');
  c.fillStyle=sky; c.fillRect(-120,-120,1320,2160);
  circle(c,920,626,137); fillStroke(c,'#fff7b5',15,'#ffed97');
  drawCloud(c,133+t*24,481,131,4,.83);
  drawCloud(c,790-t*12,768,92,9,.78);
  drawCloud(c,367+t*12,950,160,1,.65);

  for (let k=0;k<2;k++) {
    for(let i=-1;i<8;i++) {
      const x=i*180-51*k, y=1110+125*k+86*Math.sin(i*573+k*13);
      c.fillStyle=k?'#ecbc90':'#6aaac2'; c.fillRect(x,y,180,510);
      c.fillStyle=k?'#c86d63':'#4d8da9'; c.fillRect(x+113,y-81,25,81);
      path(c,[[x-12,y],[x+36,y-58],[x+140,y-58],[x+193,y]]);
      fillStroke(c,k?'#c86d63':'#4d8da9',0);
      for(let j=0;j<3;j++) for(let m=0;m<2;m++) {
        rrect(c,x+26+j*48,y+25+m*90,27,56,7);
        fillStroke(c,k?'#8b7484':'#bfdade',0);
      }
    }
  }
  for(let i=-1;i<13;i++) line(c,94*i,1305,94*i,1510,14,'#455366');
  line(c,-120,1305,1200,1305,31,'#45495c');
  line(c,-120,1298,1200,1298,10,'#7f8ba0');
  c.fillStyle='#ffcb81'; c.fillRect(-120,1450,1320,660);
  for(let i=-7;i<8;i++) line(c,540+145*i,1450,540+402*i,2060,7,'#ed9966');
  for(const y of [1450,1513,1600,1720,1890]) line(c,-120,y,1200,y,6,'#ed9966');
  for(let i=-2;i<11;i++) {
    rrect(c,i*120,-160,120,348,[0,0,59,59]);
    fillStroke(c,i%2?'#ff5256':'#fff4d5',7);
    rrect(c,i*120+4,72,112,23,3);
    fillStroke(c,i%2?'#ffd9a8':'#ffbca0',0);
  }
  // Wooden counter and crockery.
  c.fillStyle='#af4b28'; c.fillRect(-120,1725,1320,400);
  rrect(c,-120,1725,1320,102,18); fillStroke(c,'#e48845',9);
  line(c,-120,1741,1200,1741,9,'#ffce87');
  for(const x of [88,992]) {
    for(let j=0;j<4;j++) {
      ellipse(c,x,1712-j*26,149,32); fillStroke(c,'#c9e6ef',9);
      ellipse(c,x,1707-j*26,125,18); fillStroke(c,'#fffbea',4,'#529cb8');
    }
  }
}

function toque(c,x,y,s) {
  c.save(); c.translate(x,y); c.scale(s,s);
  rrect(c,-128,-87,256,109,26); fillStroke(c,'#fff9ef',12);
  rrect(c,-121,-21,242,22,6); fillStroke(c,'#ff5645',0);
  c.beginPath(); c.moveTo(-118,-65);
  c.bezierCurveTo(-213,-55,-204,-203,-97,-172);
  c.bezierCurveTo(-98,-262,95,-262,97,-172);
  c.bezierCurveTo(206,-203,210,-55,118,-65);
  c.lineTo(116,-34); c.lineTo(-116,-34); c.closePath();
  fillStroke(c,'#fff9ef',12);
  for(const s of [-1,1]) line(c,s*52,-70,s*65,-115,12,'#d7cfd2');
  c.restore();
}

function flapjack(c,x,y,angle,tilt,drop) {
  c.save(); c.translate(x,y); c.rotate(angle);
  const r=31+Math.abs(tilt)*51;
  for(let i=1;i>=0;i--) {
    ellipse(c,0,21*i,155,r);
    fillStroke(c,i?'#df7322':'#ffdb6b',11);
  }
  ellipse(c,0,0,139,r*.77); fillStroke(c,gold,0);
  if(tilt>=0) {
    ellipse(c,3,-3,98,r*.55); fillStroke(c,syrup,0);
    for(const [x,h] of [[-89,84],[-51,116],[31,71],[77,95]]) {
      const yy=8+drop*h;
      line(c,x,-4,x,yy,27,syrup);
      if(drop>.4) line(c,x-4,yy-9,x-4,yy,6,'#ffad50');
    }
    c.rotate(-.16);
    rrect(c,-36,-r*.51,74,r*.49,9); fillStroke(c,'#ffe139',6);
    rrect(c,-36,-r*.58,74,r*.34,8); fillStroke(c,'#fff598',5);
  } else {
    for(let i=0;i<18;i++) {
      ellipse(c,Math.sin(i*11)*106,Math.cos(i*13)*r*.38,6,r*.05); fillStroke(c,'#df7322',0);
    }
  }
  c.restore();
}

function breakfast(c,t) {
  const [dx,dy]=shake(t,16*(1-inv(3.1,3.38,t))*inv(3.07,3.1,t));
  const zoom=kf(t,[[0,1.03],[1.3,1],[3.1,1],[3.58,1.04],[5,1.05]]);
  c.translate(540+dx,960+dy); c.scale(zoom,zoom); c.translate(-540+13*inv(3.1,3.6,t),-960);
  terrace(c,t);

  const x=356, y=1540, size=817;
  const bob=kf(t,[[0,0],[.4,-5],[.92,22],[1.32,-6],[1.7,-3],[2.99,0],[3.10,0],[3.2,46],[3.32,-9],[3.48,7],[3.6,0]]);
  const panAngle=kf(t,[[0,.03],[.45,-.08],[1,.17],[1.31,-.27],[1.57,-.09],[2,.04],[3.07,0],[3.25,.44],[3.9,.26]]);
  const hx=594, hy=kf(t,[[0,1095],[.45,1048],[.96,1205],[1.3,965],[1.64,1080],[2.9,1130],[3.2,1250],[4.3,1180]]);
  const stunned=t>=3.1 && t<4.2;
  const face=stunned?{eyes:'spiral',mouth:'o'}:
    t>=4.2?{eyes:'happy',mouth:'grin'}:
    t<1.15?{look:[1,.8],turn:.27,mouth:'smirk',browOne:1}:
    {eyes:t>2.42?'wide':'normal',mouth:'o',look:[.55,-1],turn:.2};
  const knee=Math.acos(clamp(1-(10+bob)/(size*.31)));
  drawStick(c,{
    legs:{L:[knee,-2*knee],R:[knee,-2*knee]},
    x,y,s:size,t,cols:['#1551a1','#fff9ed'],hat:'none',belt:false,blush:true,face,
    bob:bob/size,armLen:1.13,arms:{
      L:stunned?[1.32,.68]:[.91+.25*Math.sin(t*5),-1.6],
      R:{ik:[(hx-x)/size,(hy-y-bob)/size],bend:-1}
    }
  });

  // Keep the handle attached to the cook's IK target through the toss.
  c.save(); c.translate(hx,hy); c.rotate(panAngle);
  line(c,0,0,111,0,43,ink); line(c,7,-4,111,-4,19,'#9b5638');
  rrect(c,74,-32,333,77,[0,0,46,46]); fillStroke(c,'#516079',12);
  ellipse(c,240,-32,167,42); fillStroke(c,'#2b2e44',11);
  line(c,129,15,212,15,10,'#a2bbcc');
  if(t<1.3) flapjack(c,240,-67,0,.15,0);
  c.restore();
  const brim=y-size*.88+bob;
  toque(c,x,brim,1);

  if(t>=1.3 && t<3.1) {
    const u=inv(1.3,3.1,t);
    const px=lerp(807,x,u),py=lerp(836,brim-251,u)-1370*u*(1-u);
    for(let j=0;j<3;j++) {
      const f=1-Math.abs(2*u-1);
      const yy=py+(j-1)*31;
      line(c,px+147,yy,px+157+f*(100-24*j),yy+f*10,8,'#ffffffaa');
    }
    flapjack(c,px,py,-.27*(1-u)+u*TAU*2,.15+.62*Math.sin(u*TAU*2),0);
  }
  if(t>=3.1) {
    const dt=t-3.1;
    flapjack(c,x,brim-251,-.075,.15,easeOut(inv(0,.64,dt)));
    for(let i=0;i<11;i++) {
      const a=i/11*TAU+t*.2;
      const r=180+easeOut(inv(0,.56,dt))*139;
      sparkle(c,x+Math.cos(a)*r,brim-179+Math.sin(a)*r,22+10*Math.sin(13*t+i),.96);
    }
  }
}
