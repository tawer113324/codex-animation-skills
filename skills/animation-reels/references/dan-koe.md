# Branching line art

A dot becomes a branching tree. Pair a quiet setup with a turn about choices, habits or compounding. Let the glint at the tips, a pulse ring and drifting sparks carry the ending.

## Example spec

```json
{"lines": ["one choice.", "then the next."], "depth": 9, "seed": 5, "light": false}
```

The base shot runs for 4.0 s at depth 9. Preview with `--snap 1.4,2.6,3.25`.

- Use one or two lowercase `lines` of about 30 characters or less. End quietly with a full stop. The second line replaces the first as the last tips extend.
- Integer `depth` ranges from 6 to 10. Depth 9 produces 256 tips. Each level adds 0.25 s. The last tips arrive at `0.57 + (depth - 1) × 0.25` seconds.
- Vary integer `seed` to change the silhouette. `light` switches to black on white.

Check for a single unwrapped line and a crown inside the safe area. Keep hairline strokes, solid dots and a pure background when redrawing the motif. See [minimalistic-graphics](minimalistic-graphics.md) for a staircase.

Use [the dan-koe template](../assets/styles/dan-koe/template.html) for a custom scene. Save a copy beside the spec and set `"template": "my-scene.html"` to match its filename.
