# Blocky classroom adventure

The sample turns a classroom floor into lava. A child in a bright hoodie climbs across desks. A classmate misses a jump and pops into six toy blocks. Make the story legible with the sound off. Design original characters and faces with one funny problem and one clear payoff.

## Example spec

```json
{"lines": ["the floor", "is", "LAVA"], "oof": "oof", "board": ["NO", "RUNNING"], "hoodie": "#2f6bff", "beanie": "#ffc928"}
```

The base shot runs for 4.4 s. Preview with `--snap 1.7,2.6,3.2,3.7`.

- Write one to three `lines`. With three, use short setup captions at 0.5 and 2.02 s, then one big punchline at 2.28 s. With two, the first runs from 0.5 s to the jump. With one, only the punchline appears. Aim for 14 characters or less in setup captions and at most 8 in the last.
- `oof` is the reaction word above the classmate from 2.92 s. `board` takes up to two chalk lines with up to 9 characters each. Use English or Russian letters (including Ё), digits, spaces or `! ? + - =`.
- Choose six-digit hex `hoodie` and `beanie` colours that stand out against orange lava.

The floor breaks from back to front over 2 s. The hero hops from 0.44 to 1.78 s, runs, jumps at 2.28 s, lands at 2.76 s, then cheers. The classmate pops at 2.82 s. The hero reacts at 3.5 s. Check that the face and captions stay separate inside the safe area.

## Direct an original scene

Copy the template beside the spec and set `"template": "my-scene.html"`. Keep `STYLE KIT` and replace the sample under `SCENE`. Preserve the final `hf-seek` listener, initial `renderAt` call and closing tags. Build the stage, actors, props and effects once. Call `rng(seed)` at setup for any variation. Each frame should depend on `t` alone. Set all spec fields you reuse so sample words stay out of the new scene.

A child is 5.2 units tall standing on y=0 facing +z. The kit uses degrees. Position and pose the actors, move the camera, render the stage, then draw captions.

```js
const stage = makeStage(), { scene, camera } = stage;
makeRoom(scene);
const kid = makeKid({ shirt: '#2f6bff', hoodie: true, pants: '#3a3f55', hair: ['curly', '#2a1d1a'] }); scene.add(kid.root);
const word = caption('hello', { t0: .4, size: 120 });
function renderAt(t) {
  pose(kid, t < 1 ? POSES.run(t * 23) : mix(POSES.land(), POSES.cheer(t), smooth(1, 1.3, t)));
  camera.position.set(0, 5, 15); camera.lookAt(0, 4, 0);
  stage.render(); word(t);
}
```

## Character kit

- `makeKid({...})` accepts `skin, shirt, stripe, collar, pants, skirt, dungarees, shoes, sole, hair, hat, hoodie, string, badge, pack, sleeveBand, glasses, face`. Use one saturated shirt colour. Hair options include `short swoop bob long pony buns curly spiky`. Choose `beanie cap band`, a `bolt star heart` badge and optional `plaster freckles blush brow`.
- Use `pose(kid,{...})` with limb triples `[forward,side,bend]`. The lowest foot stays on `y` unless `air: true`. Keep elbows and knees soft. Emphasize movement with a whole-body lean, overshoot on takeoff and squash on landing.
- `POSES` contains `stand sit run hop leap crouch land cheer yell panic point balance flail shrug`. Give `run` a phase, `hop` and `leap` a normalized jump age, and other timed poses seconds. `crouch`, `land` and `shrug` need no arguments. Blend anticipation and recovery with `mix(poseA,poseB,k)`. `hopPath(t,stops,heights)` computes a sequence of hops.
- Call `setFace(kid,name)` or include `face` in a pose. Choose `smile happy grin focus go yell yell2 shock scared wince worry sideeye awkward blink dizzy`. Switch expressions on story beats. Add a face using `FACES.sleep = {eyes:'closed',brow:0,lift:0,mouth:'none'}`. Eye options include `dot wide happy closed shut x` and mouth options include `smile side line wavy o laugh yell YELL grin teeth tongue none`.
- `makePieces(spec)` and `popPieces(pieces,secondsSincePop,[x,y,z],floorY)` make a toy-like scatter and bounce.

### Animals

Start with the same rig. Attach ears, paws and a tail using `add` or `group` at `root tilt trunk neck head armL armR elbowL elbowR legL legR`. Use `kid.head.clear()` for a new head and `kid.trunk.remove(kid.trunk.children[0],kid.trunk.children[1])` to replace the torso and collar. Add eyes and mouth on painted planes after `pose()`, which resets the human face. White eyes show on dark fur. For short legs, scale `legL` and `legR` vertically and apply the same factor to `kid.tilt.position.y` after posing.

## Set and camera

- `makeStage({sky,sun,hemi,shadow,glow})` gives a scene, camera, lights and render function. Use cream walls, soft shadows and restrained glow. Keep a wide lens close to the hero, retreat before a runner and tilt with a jump.
- `makeRoom(scene,options)` provides walls, floor, ceiling and lamps. Call `heat(k)` on the result for light from below. For night try `makeStage({sky:'#22345f',sun:1.15,hemi:1,ground:'#3a4f80'})` and `stage.sun.color.set('#cfe0ff')` with blue walls and `lamps:0`. Paint a night window and keep one warm practical light.
- `makeStreet(scene)` gives grass, road and pavements. Try `makeStage({sky:'#7cc6ff',shadow:[-24,24,24,-30]})` outdoors.
- `PROPS` includes `desk chair bigDesk globe apple books cup backpack clock window door poster bunting shelf house tree bush cloud`. Use `chalkboard` and `chalk` for hand lettering in `paint` textures. Make new objects with `block(w,h,d,options)`, `plastic(colour)` and `add(parent,geometry,material,x,y,z)`.
- `makeLava(scene,{rings})` supplies glowing bubbles and ripples. `makeBreakingFloor(scene,{breakAt})` wants a timing function `breakAt(x,z)`. Feed event lists into `makeSplash`, `makePuffs` and `makePapers`.
- `caption(text,{t0,t1,x,y,size,tilt})` gives a drawing function `draw(t,dx,dy)`. Try size 146 for seven letters or 196 for four. Anchor a reaction at `onScreen(camera,x,y,z)`. Use `track(t,[[time,value],...])` for movement and `clamp lerp smooth easeOut back wobble` for easing and impact.

[Template source](../assets/styles/roblox/template.html)
