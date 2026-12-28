# Animated line chart

Use real values in chronological order. With only two endpoints, show those points or describe any interpolated curve as illustrative. The label should name the metric. One line and one big number are enough.

## Example spec

```json
{
  "label": "Followers",
  "values": [1.2, 2.1, 3.4, 5, 9, 24, 51, 78, 100],
  "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"],
  "final": 100000,
  "prefix": "", "suffix": "", "decimals": 0,
  "dark": false
}
```

The base shot runs for 4.0 s. Preview with `--snap 0.5,1.8,3.5`.

- `values` takes at least two nonnegative numbers. At least one must be positive. The maximum reaches the top gridline.
- Supply `labels` in point order or leave them out. With more than 12 entries the template samples every `ceil(count / 12)` labels.
- `final` rescales the running value by `final / last`. The example uses thousands for the curve and whole units for the count. Leave `final` out for unscaled data or a series ending at zero.
- Use `prefix` and `suffix` for currency and units. Set `decimals` to an integer from 0 to 20 for precision. `dark` flips to white on black. Cyrillic labels automatically select Russian number formatting. Set `locale` to `ru` or `en` to override.

The line draws from 0.3 to 3.0 s. Verify the last number against the data and inspect the widest value for overflow. Check sharp changes for spline overshoot. For localized separators or different curves, edit `fmt` or the Bézier path in a template copy.

Use [the graph template](../assets/styles/graph/template.html) for a custom scene. Save a copy beside the spec and set `"template": "my-scene.html"` to match its filename.
