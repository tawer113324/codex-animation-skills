# Voxel construction

A cottage assembles on a grassy hill. The chimney lands last with a puff of dust, the windows light up and smoke rises. Focus on the build and its finishing touch.

## Example spec

```json
{"lines": ["block by block", "home."]}
```

The base shot runs for 4.0 s. Preview with `--snap 0.9,2.45,2.9,3.6`.

- Provide one or two short `lines`. The first drops in a letter at a time at 0.3 s, then fades at 2.6 s. The second lands with the chimney at 2.7 s.
- Aim for at most 17 characters in the first line and 9 in the second. Short lowercase words work well in the pixel typeface. Check glyphs and width, especially for non-Latin text.

Keep the building inside the safe frame. Verify lit windows and rising smoke after the landing.

## Change the build

For a tower, ship or other construction, replace the block list in a template copy. Keep the progression from foundation through walls and roof to a final key block. Compute each block's position, bounce and scale from its drop time and absolute scene time. Move lights, dust, smoke, windows and camera targets to the new geometry. Use original 16×16 procedural textures with nearest filtering, blocky trees and flat clouds. Avoid game textures, logos and existing characters.

Use [the minecraft template](../assets/styles/minecraft/template.html) for a custom scene. Save a copy beside the spec and set `"template": "my-scene.html"` to match its filename.
