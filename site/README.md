# NRHP map (Vite)

Proper Vite + TypeScript site. Components in `src/components/`
(MapView, ModelLayer, SearchBox, DetailPanel, StatusBar).

## GeoParquet protocol
The map opens from `<state>/latest-buildings.json`: every building without its
model, for the dots and search. It also names the versioned parquet file to read
models from. A state without one (published before lists existed, or a local
file) falls back to reading those columns from the parquet file itself.

`src/geoparquet/` registers a MapLibre custom protocol `geoparquet://`:
- footer/metadata read **once**, when a state first has a building in view
- `geoparquet://viewport.geojson?bbox=xmin,ymin,xmax,ymax`
- `geoparquet://tile/{z}/{x}/{y}.geojson`
- `geoparquet://viewport.json?bbox=...`
Range requests only for intersecting row groups, column-pruned
(catalog vs model_blob), in-flight dedup, row-group cache.
ModelLayer uses the same client for model blobs (cap 40 resident).
Default parquet, one file per state listed in
`https://nrhp.yetigeolabs.com/states.json`, which each publish updates:
`https://nrhp.yetigeolabs.com/<state>/latest.parquet`
(every model ships, quality columns noted; override with VITE_PARQUET_URL,
comma-separated for several files).

## Develop / build / test
    cd site && npm install
    npm run dev
    npm run typecheck && npm run build   # -> site/dist
    npm run test:protocol                # live S3: footer once, cache

Publish: the `publish-site-vite` workflow uploads the site to
https://nrhp.yetigeolabs.com when a change under `site/` lands on `main`, or
when run by hand. The page and the parquet files share one S3 bucket behind
CloudFront, set up by the `nrhp-site` stack in the yetigeolabs repository.
