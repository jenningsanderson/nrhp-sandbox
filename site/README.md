# NRHP map (Vite)

Proper Vite + TypeScript site. Components in `src/components/`
(MapView, ModelLayer, SearchBox, DetailPanel, StatusBar).

## GeoParquet protocol
`src/geoparquet/` registers a MapLibre custom protocol `geoparquet://`:
- footer/metadata read **once** at init, row-group bbox stats cached
- `geoparquet://viewport.geojson?bbox=xmin,ymin,xmax,ymax`
- `geoparquet://tile/{z}/{x}/{y}.geojson`
- `geoparquet://viewport.json?bbox=...`
Range requests only for intersecting row groups, column-pruned
(catalog vs model_blob), in-flight dedup, row-group cache.
ModelLayer uses the same client for model blobs (cap 40 resident).
Catalog/dots/search/extrusion exclusion come from `client.queryCatalog()`
(catalog columns only) — GeoParquet is the only catalog, no fallback.
Default parquet, one file per state (`STATES` in `src/geoparquet/client.ts`):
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
