# Climbing dot

Thin outlines rise in sequence. A white dot hops up the steps, then a ring, sparks and an orbit mark its arrival. Pair it with a short thought about steady progress or patience.

## Example spec

```json
{"lines": ["every step feels small.", "until you look back."], "steps": 5, "light": false}
```

The base shot runs for 3.8 s with 5 steps. Preview with `--snap 1.0,2.4,3.0`.

- Use one or two lowercase `lines` under about 30 characters each. Use a simple full stop. The second line appears as the dot reaches the top.
- Integer `steps` ranges from 3 to 7. More steps shorten the interval between jumps and slightly extend the shot.
- Set `light` for black on white.

Check the text for wrapping and the final orbit for clipping. For a maze, wandering line or filling circle, change the geometry in a template copy and retain one solid dot, hairline strokes, a plain background and one line of type. For branching, see [dan-koe](dan-koe.md).

Use [the minimalistic-graphics template](../assets/styles/minimalistic-graphics/template.html) for a custom scene. Save a copy beside the spec and set `"template": "my-scene.html"` to match its filename.
