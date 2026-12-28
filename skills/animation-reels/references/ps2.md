# Early-2000s console chase

The sample follows a grandmother drifting away from two police cars. She gets home for bingo while the cars collide with a fruit stand. Give an ordinary hero an improbable mission. Keep the stakes comic, with flying fruit and boxes and passers-by jumping clear. Design your own people, city, HUD and shop names.

## Example spec

```json
{"title": "MISSION PASSED", "sub": "home before bingo", "prompt": "Press ✕ to drift", "plate": "NANA", "car": "#d8c49a", "cardigan": "#e0568c", "stars": 5}
```

The base shot runs for 4.4 s. Preview with `--snap 1.7,2.5,3.4`.

- `title` is the gold game result (1–16 characters), `sub` the punchline below (up to 26). `prompt` sets up the action in at most 22 characters. Use at most one button glyph from ✕ ○ □ △.
- `plate` takes up to 7 characters. `car` and `cardigan` take six-digit hex colours (`#RRGGBB`).
- `stars` controls how many of the five wanted stars light up. Use an integer from 1 through 5.

The first bump occurs at 1.72 s. The handbrake at 2.22 s sends the sedan sideways by 2.5 s. The cars hit at 2.76 and 2.92 s. The title appears at 2.97 s and the subtitle at 3.05 s. Stars go dark in sequence between 3.4 and 3.8 s. Check that the windscreen reveals the driver, both cars take part and the title fits the safe area.

## Direct an original scene

Copy the template beside the spec and set `"template": "my-scene.html"`. Keep the HTML HUD and everything through `END OF THE STYLE KIT`. Replace the sample `SCENE`, preserving the closing HTML tags. Units are metres with +y up and people and vehicles facing +z. A minimal replacement follows.

```js
const stage = new Stage($('c')), scene = stage.scene, LAMPS = [];
mood({}); nightSky(scene);                                    // before anything that bakes light
streetLamp(scene, LAMPS, -4, 2);                              // lamps and neon first, then buildings and ground
const wet = tex(256, 256, (g) => { rect(g, 0, 0, 256, 256, '#5c5a72'); speckle(g, 0, 0, 256, 256, 4000); });
const road = new Build().quad([-40,0,20],[40,0,20],[40,0,-5],[-40,0,-5],40,14).mesh(wetMat(stage, wet), scene, { lamps: LAMPS });
stage.dry.push(road);                                         // ground never mirrors itself
const guy = person({ top: '#c0a050', moods: ['calm', 'shock'] }, scene);
function pose(t) {                                            // place everything from t alone
  lampsNear(LAMPS, 0, 0); guy.setMood(t > 2 ? 'shock' : 'calm'); POSE.idle(guy, t);
  const C = stage.cam; C.position.set(.5 * t - 1, 1.3, 5); C.lookAt(0, 1.2, 0); C.fov = 46; C.updateProjectionMatrix();
}
function renderAt(t) { stage.render(t, pose, { ghost: .24, back: 1 / 45 }); /* then the HUD */ }
window.addEventListener('hf-seek', (e) => renderAt(e.detail.time)); renderAt(window.__hfThreeTime || 0);
```

Put the camera low and close. Combine soft textures, patchy light and fog with something bright reflected in the road. The ghost pass renders each frame twice. Compute every position from `t` alone so both passes and random seeks stay consistent. For hard pixels and unstable edges see [low-poly](low-poly.md).

## Kit

### Motion and geometry

- `kf(t, [[time,value,ease]])` interpolates keys using smooth `s` by default, linear `l`, `in`, `out` or `back`. `travel(t, [[time,speed]])` returns distance. Use `ring(t,t0,freq,damp)` for impacts and `wob(t,a,b,c)` for camera shake.
- Use `smooth`, `lerp`, `clamp`, `mod` and deterministic `hash(a,b)` in motion code. Reserve `rnd()`, `rr(a,b)` and `pick(list)` for initial construction.
- Start `new Build()` with `.at(x,y,z,rx,ry,rz)` and `.ink(colour)`. Chain `.box(w,h,d,x,y,z)`, `.quad(a,b,c,d,nu,nv)`, `.tube(r0,r1,height)`, `.ball(rx,ry,rz)`, `.beam(from,to,width)`, `.loft(rings)` or `.tri`. Finish with `.mesh(material,parent,{crease,lamps})`. Pass `lamps` only to static objects because the light is baked. Use `group(parent,x,y,z)` for moving assemblies.

### Paint and light

- `tex(w,h,draw)` paints a canvas with `rect`, `speckle`, `grime`, `shade`, `blot` and `words(g,text,x,y,size,colour)`. Clothing can use `KNIT` and `CLOTH`.
- `mat({map,tint,glow,env,unlit,alpha})` provides vertex lighting, chrome via `env`, unlit signs and `cut`, `blend` or `add` alpha. Add ground made with `wetMat(stage,map,{metres,wet})` to `stage.dry` to prevent self-reflection.
- Start with `mood({sky,ground,key,keyDir,fog,fogRange,fill})`. Use `mood({})` for night. Call `lampsNear(lamps,x,z)` every frame for the closest eight lights. Use `flashLight(i,x,y,z,range,r,g,b)` with slots 0–5 for moving lights.
- Build `nightSky(parent)`, `streetLamp(parent,lamps,x,z,turn)` and `neon(parent,lamps,text,x,y,z,w,h,0xff3d6e,{face:'z',vertical,range,power})` before baking the street. Use `lampGlow(lamps,sprites)` every frame.
- Set facades with `building(parent,lamps,x,z,w,d,h,wall,{s:[shop,shop]},{faces:'s'})`. North is −z and east is +x. Use `wallTex(kind,base,trim)` for brick or panel and `shopTex(name,kind,base,light,neon)` for glass or a shutter.

### Actors, vehicles and effects

- `person({skin,hair,style,glasses,old,top,topTex,pants,head,moods,seated},parent)` supports `setMood` using prebuilt `calm`, `focus`, `grit`, `smug` or `shock`, plus `reach('L',x,y,z)` for hand placement. Use `POSE.idle`, `walk`, `cheer` or `panic` with `(person,t,offset)`.
- `car({paint,shine,police,plate,trim,lights,dirt},parent)` supports `spin(angle)`, `steer(angle)` and `lean(pitch,roll,lift)`. Attach a seated person to `seat.L` and luggage to `rack`. `carGlow(car,sprites,{flash:[red,blue],brake})` handles glare and signals.
- Use `new Sprites(max,parent)` and call `begin()`, `put(kind,x,y,z,size,r,g,b,a,{add,vel,rot})`, then `end()` each frame. Kinds 0–3 are smoke, glow, streak and speck. `bakeFlight([{t0,p,v,r}])` precomputes debris trajectories. Query them with `.at(i,t,out)`.

### Screen

- `new Stage(canvas)` provides the low-resolution image, wet mirror, ghost, glow and interlace. Render with `.render(t,pose,{ghost,back})`, then update the HUD. Hide unused HUD elements.
- `makePrompt(el,text)`, `fitText(el,width)`, `makeStars(el,n)` and `makeTitle(el,text)` handle the interface. Use `drawRadar(canvas,{me:{x,z,yaw},roads:[[x0,z0,x1,z1,width]],blips:[{x,z,c}],metres})` for the map.

[Template source](../assets/styles/ps2/template.html)
