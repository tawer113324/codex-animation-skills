# Flat-vector space explainer

One question unfolds as planets slide in from alternating sides. A bright tag appears with the answer. Keep one idea per shot and use original artwork.

## Example spec

```json
{"lines": ["Could every planet fit", "between Earth and the Moon?", "At its farthest, yes."], "tag": "They all fit"}
```

The base shot runs for 4.0 s. Preview with `--snap 0.7,1.7,2.85`.

- Write one to three short `lines`. Caption slots start at 0.15, 1.30 and 2.53 s. Missing slots are blank. Use all three for a two-part question and answer.
- Keep the rounded `tag` below about 18 characters. Check the word widths against the planets and keep each caption on one line.
- A Cyrillic caption or tag selects the built-in Russian planet and distance labels. For other languages edit the displayed names and tags in a template copy. Keep the internal `Saturn` comparison intact for the rings.

## Geometry and new subjects

The example uses a 406,700 km centre-to-centre distance at lunar apogee, Earth and Moon radii of 6,371 and 1,737 km, and seven diameters totalling 380,010 km. These settings leave 18,582 km between surfaces, rounded to 18,600 km in the label. Retain the qualifier about the Moon being farthest away. Verify numbers for the requested topic before rendering.

For a new subject, replace the objects, labels and scale calculations in a template copy. Use a navy-purple gradient (`#140c3f` to `#0c0830`), soft haze, twinkling stars and a few four-point glints. Give planets flat bands or blotches, a shadow crescent on the left and a diffuse halo. Slide items in with slight overshoot, pulse once on the final beat and keep the white sentence-case caption low in the frame. Use coloured label pills with Poppins 600. Draw original subjects without borrowing channel mascots or art.

Use [the kurzgesagt template](../assets/styles/kurzgesagt/template.html) for a custom scene. Save a copy beside the spec and set `"template": "my-scene.html"` to match its filename.
