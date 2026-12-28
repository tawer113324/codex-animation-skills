# Exploded product view

A phone rotates slowly on a dark stage. Six numbered callouts follow separating components. Use verified specifications or explicitly illustrative text for a concept product. A dry joke also works for a playful brief.

## Example spec

```json
{
  "title": "Phone", "subtitle": "Exploded view",
  "labels": [["Cover glass", "toughened · 0.6 mm"], ["OLED display", "6.3 in · 120 Hz"], ["Titanium frame", "grade 5 · 7.8 mm"],
             ["Logic board", "3 nm chip · 8 GB"], ["Battery", "3,582 mAh"], ["Back glass", "matte · magnet ring"]],
  "time": "9:41", "date": "Saturday 1 November", "accent": "#F08A5D"
}
```

The base shot runs for 4.2 s. Preview with `--snap 1.0,3.8`.

- Supply exactly six `labels` arrays, each with a name and optional note. Use cover glass, display, frame, logic board, battery and back in that order. Aim for 16 characters for the name and 22 for the note. Use `["", ""]` to hide a callout.
- `title` and `subtitle` appear in uppercase. `time` and `date` are printed on the lock screen.
- `accent` is a six-digit hex colour (`#RRGGBB`) for numbers, leader dots and the battery stripe.

Check the assembled and separated views. Labels should sit in their own right-hand column, numbered top to bottom within the safe area.

## Change the model

Copy the template for another layered object such as a watch or tablet. Changing the JSON alone preserves the phone geometry.

- Set `PW`, `PL` and `PR` for width, length and corner radius. `slab(w,l,r,thickness,material)` makes a rounded layer and `tex(w,h,draw)` paints its canvas texture.
- `part(y)` takes the exploded height. The board and battery share a group. Keep `Y0` (assembled heights) and `ORDER` (release sequence) consistent with the new groups.
- Update `ANCHORS` for each leader using `[partIndex, [x, y, z]]` in local coordinates. Keep six spec entries, including any hidden labels.

Use [the breakdown template](../assets/styles/breakdown/template.html) for a custom scene. Save a copy beside the spec and set `"template": "my-scene.html"` to match its filename.
