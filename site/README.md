# NRHP map (Vite)

Proper Vite + TypeScript site. Components in `src/components/`
(MapView, ModelLayer, DetailPanel, StatusBar).

## GeoParquet protocol
`src/geoparquet/` registers a MapLibre custom protocol `geoparquet://`:
- footer/metadata read **once** at init, row-group bbox stats cached
- `geoparquet://viewport.geojson?bbox=xmin,ymin,xmax,ymax`
- `geoparquet://tile/{z}/{x}/{y}.geojson`
- `geoparquet://viewport.json?bbox=...`
Range requests only for intersecting row groups, column-pruned
(catalog vs model_blob), in-flight dedup, row-group cache.
ModelLayer fetches available model blobs by viewport at zoom 13.5 or closer
(cap 40 resident); it does not fetch a manifest or whole-file catalog. Default parquet:
https://yetigeolabs-nrhp-usw2.s3.us-west-2.amazonaws.com/latest.parquet
(manual-only; override with VITE_PARQUET_URL at build time).

## Develop / build / test
    cd site && npm install
    npm run dev
    npm run typecheck && npm run build   # -> site/dist
    npm run test:unit                    # offline viewport and row-selection checks
    npm run test:protocol                # live S3: footer once, cache

Publish: `.github/workflows/publish-site-vite.yaml` builds `site/dist` and
deploys it to GitHub Pages. S3 access requirements are in
`pipeline/PUBLISHING.md`.
