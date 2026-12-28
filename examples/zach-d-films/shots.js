import * as THREE from 'three';
import { makeHuman } from './human.js';
import { sparks, streak } from './props.js';
import { materials } from './materials.js';
import { V, cam, ikArm, kf, place, smooth, range } from './anim.js';

export const DURATION = 5;
export const CAPTIONS = [], FADES = [];
export const SHOTS = [{ start: 0, end: DURATION, build: boxingRing }];

function part(parent, geometry, material, x, y, z) {
  const mesh = new THREE.Mesh(geometry, material);
  mesh.position.set(x, y, z);
  mesh.castShadow = mesh.receiveShadow = true;
  parent.add(mesh);
  return mesh;
}

function glove(wrist, side) {
  const red = new THREE.MeshPhysicalMaterial({
    color: 0xee1224, roughness: .34, clearcoat: .3, clearcoatRoughness: .3,
    bumpMap: materials().cloth.bumpMap, bumpScale: .16
  });
  const pearl = new THREE.MeshStandardMaterial({ color: 0xfff2d5 });
  const black = new THREE.MeshStandardMaterial({ color: 0x111424 });
  const pad = (material, x,y,z, a,b,c) => {
    const m = part(wrist, new THREE.SphereGeometry(1,40,30), material, x,y,z);
    m.scale.set(a,b,c);
    return m;
  };
  wrist.children[0].visible = false;
  pad(red, 0,-.077,.009, .098,.115,.1);
  pad(red, -.07*side,-.068,.060, .05,.085,.044).rotation.z = -.37*side;
  for (const [r,y,h,m] of [[.078,.025,.089,red],[.079,.024,.044,pearl],[.079,.069,.008,black],[.082,-.015,.009,black]]) {
    part(wrist,new THREE.CylinderGeometry(r*.975,r,h,40),m,0,y,0);
  }
  for (let i=0;i<2;i++) {
    const seam = part(wrist,new THREE.TorusGeometry(.098,.0013,6,56),black,0,-.077,.009);
    seam.rotation.y = side*(.5+.2*i);
    seam.scale.y = 1.17;
  }
}

// A fixed plane in camera space keeps the radial cracks attached to the lens.
function crackedLens(camera) {
  const c = document.createElement('canvas');
  c.width=1080; c.height=1920;
  const ctx=c.getContext('2d');
  ctx.translate(540,950);
  let seed=217;
  const rand=()=> (seed=seed*16807%2147483647)/2147483647;
  const rings=[];
  for (let i=0;i<16;i++) {
    const angle=(i+rand()*.65)*2*Math.PI/16;
    ctx.beginPath(); ctx.moveTo(0,0);
    const spoke=[];
    for (let j=0;j<12;j++) {
      const r=(j+rand()*.35+.3)**1.68*19;
      const a=angle+.13*(rand()-.5);
      const xy=[Math.cos(a)*r,Math.sin(a)*r];
      spoke.push(xy); ctx.lineTo(...xy);
    }
    rings.push(spoke);
    ctx.strokeStyle='#14274d99'; ctx.lineWidth=7; ctx.stroke();
    ctx.strokeStyle='#e7ffffee'; ctx.lineWidth=3.8; ctx.stroke();
  }
  rings.forEach((s,i)=>s.slice(0,6).forEach((pt,j)=>{
    if (rand()<j*.11) return;
    ctx.beginPath(); ctx.moveTo(...pt);
    ctx.lineTo(...rings[(i+1)%16][j]);
    ctx.strokeStyle='#d2f6ffc9'; ctx.lineWidth=2.7; ctx.stroke();
    ctx.lineTo(...s[j+1]); ctx.fillStyle='rgba(180,245,255,'+rand()*.45+')'; ctx.fill();
  }));
  const h=2*Math.tan(camera.fov*Math.PI/360)*.09;
  const tex=new THREE.CanvasTexture(c); tex.colorSpace=THREE.SRGBColorSpace;
  const glass=part(camera,new THREE.PlaneGeometry(h*9/16,h),
    new THREE.MeshBasicMaterial({map:tex,transparent:true,depthTest:false,depthWrite:false}),0,0,-.09);
  glass.castShadow=false; glass.renderOrder=100;
  return glass;
}

function boxingRing({makeStage}) {
  const scene=makeStage({shadowSize:1.9,sun:1.85});
  const sky=scene.userData.sky.material.uniforms;
  for (const [name,color] of Object.entries({top:0x030632,mid:0x2d1269,horizon:0x245fc4,floorC:0x090c36})) sky[name].value.set(color);
  const boxer=makeHuman('sport');
  scene.add(boxer.root);
  materials().cloth.color.set(0x162551);
  glove(boxer.j.lWr,1); glove(boxer.j.rWr,-1);
  const headband=part(boxer.j.head,new THREE.CylinderGeometry(.096,.096,.027,48),
    new THREE.MeshStandardMaterial({color:0xe1162d}),0,.157,.002);
  headband.scale.set(.958,1,1.04);
  const rim=new THREE.DirectionalLight(0x4eeeff,3.8);
  rim.position.set(1,1,-1); scene.add(rim);
  const hit=new THREE.PointLight(0xff9b37,0,1.3);
  hit.position.set(0,1.53,.81); scene.add(hit);

  // Ropes and banks of stadium bulbs.
  for (let i=0;i<4;i++) {
    const mat=new THREE.MeshStandardMaterial({color:[0x2357e3,0xfcfbea,0xf01632,0xfbfbf0][i]});
    part(scene,new THREE.CylinderGeometry(.03,.03,10,16),mat,0,.4+.29*i,-1.4).rotation.z=Math.PI/2;
  }
  for (let k=-3;k<=3;k++) {
    const rail=new THREE.Group();
    scene.add(rail); rail.position.set(1.43*k,2.4,-2.7);
    rail.rotation.z=.1*k;
    for (let i=0;i<5;i++) for (let j=0;j<2;j++) {
      const lamp=new THREE.MeshBasicMaterial({color:new THREE.Color(3,5,10)});
      part(rail,new THREE.SphereGeometry(.072,12,8),lamp,(i-2)*.185,j*.185,0).castShadow=false;
    }
  }

  const camera=cam(39);
  scene.add(camera);
  const lens=crackedLens(camera);
  const sparksFx=sparks(156,{speed:1.8,spread:3,life:1.16,size:.022,gravity:-1.35,dir:V(0,0,-1)});
  scene.add(sparksFx);
  const lines=Array.from({length:20},(_,i)=>streak(i%2?0xa9ffff:0xffbc47));
  scene.add(...lines);
  return {scene,camera,update(t) {
    const jab=kf(t,[[0,0],[.54,-.06],[.85,1],[1,.91],[1.37,0]]);
    const cross=kf(t,[[0,0],[1.48,0],[1.94,-.13],[2.5,.57],[2.92,.74],[3.25,1],[3.38,.98],[3.92,0]]);
    const bounce=.015*Math.sin(t*7);
    const turn=-.23*jab+.31*cross;
    const lean=.08*jab+.1*cross;
    boxer.setPose({
      spine:[.06+lean,turn*.55,Math.sin(t*5)*.045],chest:[bounce,turn*.45,0],
      neck:[-.02-lean,-turn,-.03],lHip:[0,0,.19],rHip:[0,0,-.2]
    });
    boxer.setMouth(.08+.45*Math.max(cross,jab));
    ikArm(boxer,'l',V(.195-.14*jab,1.491+.052*jab+bounce,.264+.455*jab),V(.5,1.2,.03),V(-1,0,0));
    ikArm(boxer,'r',V(-.203+.217*cross,1.47+.104*cross-bounce,.27+.49*cross),V(-.47,1.2,0),V(1,0,0));
    const knuckle=boxer.j.rWr.localToWorld(V(0,-.185,.0));
    const dt=t-3.25;
    const flash=dt<0?0:Math.exp(-dt*12);
    hit.intensity=flash*3.1;
    lens.visible=dt>=0;
    lens.material.opacity=1-.48*smooth(range(t,3.37,4.55));
    sparksFx.position.set(0,1.55,.855); sparksFx.update(dt);

    lines.forEach((line,i)=>{
      const a=i/20*Math.PI*2+t*.9;
      const r=.125+.016*Math.sin(i*17);
      const p=knuckle.clone().add(V(r*Math.cos(a),r*Math.sin(a),-.065-(i%3)*.035));
      const q=p.clone().add(V(.085*Math.cos(a),.085*Math.sin(a),-.26));
      line.set(p,q,.0017,smooth(range(t,2,2.63))*(1-smooth(range(t,3.25,3.43))));
    });
    const camX=kf(t,[[0,.24],[1.54,-.31],[2.44,-.69],[3.24,0],[4.99,.16]]);
    const camZ=kf(t,[[0,1.97],[.87,1.61],[1.59,1.8],[2.5,1.35],[3.25,1.16],[3.83,1.91],[5,1.69]]);
    const jolt=flash*Math.cos(dt*91);
    place(camera,[camX+.049*jolt,1.52+.08*Math.sin(2*t)+.06*jolt,camZ],[0,1.467+.08*cross,.19],.034*Math.cos(t*4)+.09*jolt);
    return {bloom:.55+flash*.9,exposure:.89+.85*flash};
  }};
}
