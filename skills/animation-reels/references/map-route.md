# Animated city route

The camera follows a route through a schematic white city before pulling back as a pin drops. The locations and geometry are illustrative. Keep one route, one pin and a simple destination card.

## Example spec

```json
{
  "destination": "Iron Yard Gym", "minutes": 9, "distance": 2.8, "unit": "km",
  "places": ["North Quay", "Botanic Gardens", "Market Hall", "Elm Park", "The Canal"],
  "accent": "#2f7cf6", "seed": 7
}
```

The base shot runs for 4.0 s. Preview with `--snap 1.0,2.8,3.8`.

- Supply a `destination` of about 26 characters or fewer and positive numbers for `minutes` and `distance`. Write `2.8` as a JSON number even for Russian decimals. Use `km`, `mi` or `m` for `unit`. If estimating one quantity for an illustrative animation, disclose the estimate. Use the user's route data for an actual trip.
- `places` takes five decorative labels in order from the start to the left park, middle block, right park and river. Empty strings hide individual labels. Set `locale` to `"ru"` for Russian defaults, ETA, arrival text and units. The default is `"en"`. Keep `unit` as `"km"` or `"mi"` in either locale. Translate any supplied place names yourself.
- `accent` is a six-digit hex colour (`#RRGGBB`) for the route, dot and ETA icon. The pin stays red. Change the integer `seed` to rearrange buildings.

Check that street labels clear the ETA and that the final destination card is on screen.

## Redraw the route

The default path goes north, east, north, east and north. Edit `WP` in a template copy to change the `[x,z]` waypoints. Street lines run along multiples of 4. Use x from −36 to 36 and z from −88 to 24. North points toward negative z. Adjust the pull-back target `new THREE.Vector3(3, 0, -27)` and the label positions `LBL` with the route. Preview both ends and each turn.

Use [the map-route template](../assets/styles/map-route/template.html) for a custom scene. Save a copy beside the spec and set `"template": "my-scene.html"` to match its filename.
