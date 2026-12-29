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
Default parquet:
https://yetigeolabs-nrhp-usw2.s3.us-west-2.amazonaws.com/latest.parquet
(manual-only; override VITE_PARQUET_URL).

## Develop / build / test
    cd site && npm install
    npm run dev
    npm run typecheck && npm run build   # -> site/dist
    npm run test:protocol                # live S3: footer once, cache

Publish: workflow builds `site/dist` and syncs to S3 bucket root
(see pipeline/workflows/publish-site-vite.yaml; Jennings lands workflow).
`parquet-connector.js` is superseded by `src/geoparquet/`.
