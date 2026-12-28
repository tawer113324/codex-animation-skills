# Retro low-poly short

The built-in scene shows a dog waiting on a railway platform. A passing train hides the dog from about 1.2 to 2.67 s. The dog reappears in a changed season and turns its head between 3.45 and 3.95 s.

## Example spec

```json
{"lines": ["he waited every day", "for almost 10 years"], "sign": "SHIBUYA", "prev": "EBISU", "next": "HARAJUKU", "snow": true}
```

The base shot runs for 4.8 s. Preview with `--snap 0.9,2.1,3.0,3.9`.

- Supply one or two `lines`. Keep them below about 26 characters, lowercase without final punctuation. The first is visible from 0.3 to 2.6 s, the second from 2.6 s onward. Check factual claims if telling a true story.
- The pixel letters on the sign support English and Russian letters (including Ё), digits, spaces, dots and hyphens. `sign` fits 10 large or 20 small characters. `prev` and `next` fit 9 each. For another script, redraw the bitmap glyphs in a template copy and use valid spec placeholders.
- `snow` changes spring petals to falling snow and adds snow to the dog. Set it to `false` to keep spring.

Check for a clear silhouette and readable yellow captions within the safe frame. For a short excerpt, 2.75 s starts after the train clears.

## Change the story

Build original models in a template copy. Render at 360×640 and upscale 3× with nearest-neighbour filtering. Snap vertices gently in the shader, dither the colours and light the geometry with warm flat light. Use boxes, cones, cylinders and procedural 16–64 px textures with nearest filtering. Put a wide lens close to the subject. Set small yellow text with a thin black outline about two thirds down the frame.

Use [the low-poly template](../assets/styles/low-poly/template.html) for a custom scene. Save a copy beside the spec and set `"template": "my-scene.html"` to match its filename.
