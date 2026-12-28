# Paper collage explainer

Pose one question. Give its physical cause a visible action. The example uses a folded map where the Tibetan Plateau pops up and a plane changes course. Verify the number and causal explanation before publishing. Avoid implying that no flights ever cross the region.

## Example spec

```json
{"title": ["Why planes", "avoid Tibet"], "highlight": "Tibet", "label": "avg 14,800 ft", "region": "TIBET", "from": "EUROPE", "to": "EAST ASIA"}
```

The base shot runs for 4.4 s. Preview with `--snap 0.6,1.7,2.3,2.6,3.2,4.0`.

- Use one or two `title` lines, ideally below 16 characters each. Set `highlight` to an exact substring of one title line, including case, or `""` for none. Always update both fields together to avoid leaving the example highlight.
- Aim for at most 18 characters in `label`, 10 in `region` and 12 each in `from` and `to`. Spaces in `to` split it into separate strips.
- Optional `accent` defaults to `#ffd800` for the highlighter and emphasis. `line` defaults to `#e0261c` for the route. Use six-digit hex values.
- The example's route and landform are fixed. For a different story move the map, cut-outs, route and animation in a template copy. Leave the built-in `world` data intact.

The route runs ahead of the plane until 1.8 s, the paper bulges, then mountains pop at 2.33 s. The headline rises at 2.5 s and the marker swipes between 2.83 and 3.1 s. The label lands from 2.92 to 3.17 s. Inspect the stills for a readable headline and no overlap with the plane. Keep text at least 44 px high in the final frame.

## New scene

Copy the template beside the spec and set `"template": "my-scene.html"`. Keep `STYLE KIT`. Replace the sample under `SCENE` through the end of `draw(t)`. Preserve `renderAt`, the `hf-seek` listener, initial render, readiness flags and closing tags. Build the desk once. Place objects from time alone in `draw(t)`. Reuse fields from the builder's `DEFAULTS` or define additional text in the copied scene.

The desk spans x/z with +y up and +z toward the camera. One map unit represents 1,000 km. A complete replacement of the sample set and draw function follows.

```js
const key = lamp(scene, { dir: [-.95, 1.15, 1.15], color: 0xfff0dc, intensity: 3, size: .16 });
lamp(scene, { dir: [.25, 1.3, .35], color: 0xdfe8f2, intensity: 1, size: 1, map: 2048, bias: -.001 });
scene.add(new THREE.HemisphereLight(0xfff6ea, 0xb39b7c, .62), desk());
const map = await paperMap({ lat: -16, lon: -64, box: [-4, -4.4, 4, 4], creaseX: [-1.6, 1.6], creaseZ: [.4] }); scene.add(map.mesh);
const [x, z] = map.at(-16.5, -68.1), p = pin(); p.position.set(x, map.y(x, z), z); scene.add(p);
const hill = popup(range({ width: 2.6, h: 4, seed: 9, peaks: [[.3, .7, .3], [.6, 1, .34]] }), { x, z: z - .3, lean: .35 }); scene.add(hill);
const card = headline(SPEC.title, { width: 4.4, highlight: SPEC.highlight }), up = popup(card, { z: -2.2, lean: .5 });
card.position.y = .6 + card.userData.height / 2; scene.add(up);
function draw(t) {
  hill.open(poses(POP, t, 1.0)); up.open(poses(POP, t, 1.5)); card.userData.swipe(smooth(2, 2.4, onTwos(t)));
  aim({ x: 0, y: .4, z: -.4, dist: 13.4 - t * .2, el: 48, az: -4 + t }); develop(t, new V3(0, .4, -.4), .7);
}
```

## Paper and motion

- Animate the camera at continuous time `t`. Move paper using `onTwos(t)` and `stepOf(t)` at 12 steps per second. `poses(list,t,t0)` assigns one value per step. `POP` supplies a snap-open pose sequence. Use `jitter(id,t,amount)` for small shifts and `keys([[t,v],...],t)` for keyframing. Keep `rng` for setup and use deterministic `hash` while drawing.
- `desk(color)` supports `sheet(poly,{tex,box,color,back,thick,folds,fold})` with physical edges and creases. `rectCut(w,h,seed)` gives hand-cut outlines. `flat(mesh)` lays a sheet down. Use `newsprint(w,h,columns,seed)` or `gridPaper()` for surrounding paper. Fly `scraps(n,{at,spread,speed,colors})` with `.fly(age,groundY)`.
- `photo(setup,{w,h})` captures a model built with `studio(scene,{dir})`. Print dots with `halftone(canvas,{pitch,gamma,lift,keep,spot})`. Mark materials with `userData.spot` for spot colour. Use `cutout(canvas,{width,edge,folds,fold})` for a white scissor edge or `print(canvas,{width})` for a rectangle. Ready-made elements include `airlinerCut(width)`, `markerCut(width)`, `range({width,h,seed,peaks,folds})` and `rangePhoto`.

## Map and type

- `await paperMap({lat,lon,box,creaseX,creaseZ,land,sea})` returns a folded relief map. Use `.at(lat,lon)` for `[x,z]` and `.y(x,z)` for the surface height. For swelling or rippling set `.wave.dome = {x,z,rx,rz,h}` or `.wave.ring = {x,z,r,w,h}` and call `.refresh()`. A line through the centre follows a great circle.
- `region(map,[[lat,lon],...])` gives a polygon for `sheet`. Use `pin(color)` and `thread(radius,color)` with `.lay(points,soft)` to trace routes.
- The bundled [world data](../assets/styles/vox/world.json) contains Natural Earth coastlines and lakes plus NOAA ETOPO1 relief. It has no political borders. Label regions carefully.
- `headline(lines,{width,highlight})` provides a serif card with `.userData.swipe(0..1)` and `.userData.tip(p)` for marker position. `strip(text,{size,bg,fg})` makes a bold label. Keep one headline and one number. Reserve yellow for emphasis and red for routes against neutral paper and halftones.

## Camera

Hinge the subject with `popup(mesh,{x,y,z,lean,yaw})` and drive `.open(0..1)`. Lean back by 0.3 or more for a downward camera. Use `lamp(scene,{dir,size,intensity})` for contact shadows and `moveLamp` to follow framing. Call `aim({x,y,z,dist,el,az})` before `develop(t,focus,blur)` for depth of field and grain. Design original cards and cut-outs with no borrowed logos or footage.

[Template source](../assets/styles/vox/template.html)
