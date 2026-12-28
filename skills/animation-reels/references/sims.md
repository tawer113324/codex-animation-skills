# Cutaway life simulator

The sample turns breakfast into a disaster. The toaster erupts, the crystal above the cook turns red and the needs plunge. Use an ordinary situation, an original protagonist and one ironic game notification. Keep the angled cutaway view, painted textures and glossy blue panel. Draw original interface art and props.

## Example spec

```json
{"lines": ["New skill: Cooking", "level 0"], "needs": ["Hunger", "Fun", "Comfort", "Energy"], "wallpaper": "teal", "shirt": "#6a5136"}
```

The base shot runs for 4.4 s. Preview with `--snap 1.9,2.6,3.4`.

- Supply one or two short `lines`, ideally up to 19 characters then 24. Pair a proud notification with a deadpan second line. Omit final punctuation.
- `needs` must contain exactly four strings. Aim for 8 characters or fewer per need.
- Set `wallpaper` to `teal`, `mustard`, `rose` or `sky`. Use a six-digit hex `shirt` colour (`#RRGGBB`).

The bread goes in and the lever drops by 1.0 s. The toaster rattles and smokes as the cook leans in during 1.3–2.3 s. It erupts at 2.3 s. The crystal turns red at 2.4 s, the bars fall until 3.0 s and the notification appears at 2.82 s. A slice lands on the cook's head at 3.3 s. Check that the message clears the crystal and the face, hands and text stay visible.

## New story

Copy the template beside the spec and set `"template": "my-scene.html"`. Replace the sample `SCENE` after `STYLE KIT`. Preserve the final `hf-seek` listener, initial render call and closing tags. Distances are metres. Positive x points right, y up and z toward the camera. Parent `p` may be a group or `null` for the scene. `ry` is rotation in radians and `t0` is start time in seconds.

1. Build two full-height back walls with a side wall stepping down toward the camera. Keep the front wall at 16 cm. Add another room behind this one and grass outside.
2. Stage the protagonist side-on, with face and hands visible to the right of centre. Leave room for the needs panel at x=70–566 and y=1112–1474 and the message at y=256–456. Feet and scattered props can go behind the panel.
3. Start each pose from `{...STAND}`. Hand and foot targets use the character's local space with +x to their left, +y up and +z forward. Use yaw 0 for camera-side and `-Math.PI/2` for left. Keep the body upright, let the arms do the acting and change expressions in a single frame.
4. Write one pose function per action and blend actions with `mixPose`. Precompute start and end points for flying objects and interpolate along ballistic arcs. Set every movement from `t` alone in `renderAt(t)`. Render the scene and update HUD positions after posing the actors and camera.
5. For night, set `scene.background` and `scene.fog.color` to dark blue. Dim and tint `hemi`, `sun` and `fill`. Add a warm shadow-casting `THREE.SpotLight` and `halo` at a practical lamp. Drive all lights with one parameter for a sudden blackout.
6. For an animal use `tube` geometry with painted textures, limbs reaching toward targets and a `top()` method. Keep the crystal and foot ring with the protagonist.

## Camera, time and actors

| Function | Usage |
|---|---|
| `gameCam({target:[x,y,z],az,pitch,zoom,shake})` | Angles use degrees. Zoom is pixels per metre. Try 180 for a house and 430 for a medium character shot. |
| `track(t,[[time,value],...])` | Smooth curve for numbers or arrays. |
| `smooth(a,b,t)`, `pop(age)` | A gradual transition or an overshoot. |
| `onScreen(point)` | Converts a 3D vector into screen coordinates. |
| `makeSim({shirt,trim,jeans,skin,hair,shoes})` | Creates a person using hex colours. |
| `.place([x,y,z],yaw)`, `.local([x,y,z])` | Position the actor and convert a world point to a local hand target. |
| `.pose(P)`, `.face(name)` | Pose the limbs and switch between `calm`, `curious` and `panic`. |
| `.top()`, `.B.head` | Find the point above the hair or attach a prop to the head bone. |
| `crystal(p,size)` | Call `.set(point,t,mood,spin,scale)` with mood from green (0) to red (1). |
| `footRing()` | Call `.set(x,z,mood,scale,opacity)`. |

## Building and furniture

- `wall([x,z],[x,z],{h,paper,cut,holes})` uses a list of `[metresAlong,height]` pairs in `cut`. The default height is 2.35. Openings use `[x,y,w,h]`. In a custom scene the kit also supports `cream` and `moss` paper.
- `floor(x0,x1,z0,z1,colour,kind)` takes `tile`, `planks` or `carpet`. Add `door(wall,x)` or `windowFrame(wall,x,y,w,h)` with a matching opening. Use `picture(wall,x,y,w,h,draw)` for a framed 96 px canvas and `roomLight(x,z,strength,reach)` for ceiling light.
- `lawn()`, `road(z)`, `path(x,z,w,d)`, `tree(x,z,size)` and `hedge(x,z,length,ry)` build the exterior. Rotate a hedge by `Math.PI/2` to run along z.
- `counter(p,length,x,z,ry,{back})` extends along +x with doors toward +z. It stands 0.9 m tall. Use `back:true` for doors behind. `fridge`, `stove`, `sofa` and `bed` take `(p,x,z,ry)`. A sofa or bed accepts a final colour.
- Add `table(p,x,z)`, `chair(p,x,z,ry)`, `lamp(p,x,z,height)`, `plant(p,x,y,z,size)`, `bin(p,x,z,colour)` and `rug(x,z,w,d)`. Use `blob(p,w,d,x,z,opacity)` for contact shadows.
- `toaster(p,x,y,z,ry,size)` supports `.set({lever,heat,char})` in 0–1. Shake and stretch through `.k`. `bread(p,burnt)` makes a slice.

## Custom objects and effects

- Use `group(p,x,y,z,ry)` and `add(p,geometry,material,x,y,z,{r:[rx,ry,rz],cast,recv})`. Helpers include `box(p,w,h,d,material,x,y,z)`, `rbox(p,w,h,d,radius,material,x,y,z)` and `cyl(p,rTop,rBottom,h,material,x,y,z)`.
- `tube(nu,nv,(u,v)=>[x,y,z],(u,v)=>[u,v])` makes smooth bodies with u around and v along the object. Interpolate widths with `sect([[v,a,b],...],v)`.
- Use `matte`, `gloss` and `woodTex`. Inside `paint(w,h,(g,w,h)=>...)` use `fade`, `glow`, `stroke`, `mottle`, `panel`, `darkEdges` and `tone(hex,brightness,alpha)`. Keep `rnd` and `rr` for setup. Use `hash2(i,j,seed)` or `vnoise` for deterministic variation during playback.
- `fire([{p,t0,s,tall,n,end},...])` and `smoke([{p,t0,life,v,s,k,a},...])` need `.value = t` every frame. Fire width `s` uses metres and `tall` scales its height. Smoke uses speed `v`, size `s`, shade `k` from white to black and opacity `a`.
- Update `burst({p,t0,n,speed,color,size,life,hot})` with `.set(t)`. Set `hot:true` for sparks. `halo(size,colour,opacity)` adds glow.

## Interface

- `needPanel(words)` supplies four bars. Call `.set(index,value,t)` with values between 0 and 1. Low bars blink red. Use `minus(n)` with `.set(age,x,y)` for a decrease. Draw green plus signs for a gain.
- `notice(lines,icon)` takes `.set(age)` and `bubble(icon)` takes `.set(age,x,y,t)` anchored by its tail. `ICON` includes `flame` and `toast`. Define new icons with original 120×120 SVG paths.
- Build overlays with `el(className,html)` and `show(element,on)`. Set untrusted text with `textContent` and update `style.transform` inside `renderAt`. The kit exposes `SPEC`, `CH` (0.9 m counter), `WT` (0.12 m wall) and `BLACK` for cut edges.

[Template source](../assets/styles/sims/template.html)
