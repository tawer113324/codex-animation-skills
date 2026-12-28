# Locked horizon

Build one expanding thought, such as a journey from grassland to orbit. Keep the horizon on the same pixels as worlds change in hard cuts. A tiny traveller carries the movement across each cut. Save the short white serif title for the last world.

## Example spec

```json
{"title": "Keep going", "worlds": ["savanna", "steppe", "sea", "dune", "ice", "orbit", "moon", "mars"], "grain": 1}
```

The base shot runs for 4.4 s. Preview with `--snap 0.3,0.9,1.5,1.9,2.15,2.4,2.65,3.2`.

- Use a `title` of one to three words, ideally at most 16 characters, without a full stop. It appears 0.13 s after the last cut and sharpens over 0.3 s.
- List 2–10 `worlds` in order. Alternate warm and cold, bright and dark. Avoid ending on `ice` because its pale sky reduces title contrast.
- `grain` controls the film texture. A range of 0–2 is useful. Higher grain increases file size.

| World | Traveller and setting |
|---|---|
| `savanna` | Two runners, acacia and large sun |
| `steppe` | Torch rider under the Milky Way |
| `sea` | Sailing ship at dusk |
| `dune` | Camel caravan |
| `ice` | A skier hauling a sledge |
| `orbit` | Space station at sunrise above city lights |
| `moon` | Bounding astronaut with Earth overhead |
| `mars` | Rover landing in its own dust |

For eight worlds the cuts accelerate toward frame 82 (2.73 s). Inspect a sample from every world plus the title. Give the boundary a visible contrast across its entire width. Far water and snow can go blue-grey. If the boundary blends into the sky, the next wave becomes the apparent horizon.

## Add a world

In a template copy keep `STYLE KIT` and place a new `WORLDS` entry before `SCENE`. Include its key in the spec and set `"template": "my-scene.html"`. The example below adds `salt`. A new landscape needs a `sky` and a `ground` shader. Let the kit determine their boundary.

```js
WORLDS.salt = { traveller: 'caravan', deep: .004,
  key: { from: [-.8, -.6], wrap: 4, hard: 1.5, sun: [1.6, 1.2, .9], amb: [.12, .12, .14] },     // from: towards the sun, y up is negative
  shadow: { dir: [.95, .1], len: 2, dark: .9, tint: [.4, .45, .55] }, grade: { con: .3, vig: .55 },
  map: `float relief0(vec2 g, inout float m){ vec3 v = voro(g * vec2(26., 34.) + .3 * gn(g * 30.), 3.); return .0016 * smoothstep(.10, .0, v.y) + .0004 * fbm(g * 200., 3) - .003; }`,
  look: `
  vec3 sky(vec2 px){ float y = along(px).y; return ramp(y / 960., ink(236,190,150), ink(206,176,168), ink(140,150,172), ink(70,92,128), vec3(.15, .5, 1.05)); }
  vec3 ground(vec2 px){ Hit h = hit(px, 72. * PI / 180.); Ter t = relief(h); vec3 L = aim(-70., 14.), n = nrm(t.sl); lit = sunlight(t.G, t.z, L, .04);
    vec3 c = vec3(.8, .76, .72) * (vec3(1.8, 1.35, 1.) * max(dot(n, L), 0.) * lit + vec3(.2, .23, .3) * t.ao);
    return mix(c, ink(230,186,148), .4 * exp(along(px).y / 70.)); }` };
```

- `map` defines relief at or below zero and `deep` is its depth. Optional `over` draws dust, snow or light in front. Use `live: 4` for animated ground like water and `edge` (0–1 px) to trim a bright edge.
- In GLSL `ink(r,g,b)` takes intended 0–255 output colours and returns scene light. Use `ramp(x,a,b,c,d,stops)` for a four-stop sky. `along(px)` returns the position along and height above the curve.
- `gn`, `fbm`, `ridge`, `voro`, `h1` and `h3` provide noise, cells and hashes. `grass(px,t,seed)` produces individual blades in the wind.
- `hit(px,angle)` intersects the ground (convert 70° to radians for a high view, 82° for low grazing light). `relief(h)` samples terrain. `nrm`, `aim(az,el)` and `sunlight` control normals, sun and shadows.

## Direct the shot

- `HZ`, `horizonY(x)` and `horizonTilt(x)` provide the same circle in every world. Its centre height is y=960 and both edges are at 1037. Hold the camera still. Haze at the horizon, softness at the bottom and a faint vignette are enough.
- `TRAVELLERS[name]` provides `draw(g,t,x)` plus `lean`, `sink` and optional `lift(t)`. Draw with `cap`, `blob`, `poly`, `line` and `shade`. Use `step2`, `knee` and `leg` for planted feet. Match the shadow and rim light to the world's sun.
- For a new story adjust `cutTimes(names,endFrame)`, `travellerX(t)` and `title(text,on)` under `SCENE`. Keep the traveller nearly silhouetted and around 100 px high. Call `shoot({world,t,x,frame,lift})` with local scene time and continuous horizontal motion. Check the traveller clears the title. Preserve the final seek listener and initial render call.

[Template source](../assets/styles/anthropic/template.html)
