# Publishing protocol — nrhp_buildings.parquet (Jennings 2026-12-28)

## Source of truth vs distribution
- Source of truth: `models/<state>/<county>/index.yaml` + model files
  `models/<state>/<county>/models-by-gers/<GERS_ID>.gltf` (only copy in git).
- Distribution artifact (generated, never hand-edited):
  `models/nrhp_buildings.parquet` — GeoParquet 1.1.0, with model blobs.
  The map reads model blobs directly from the S3 parquet.

## Schema
gers_id, nrhp_refs[], name, state, county, city, address,
status (finished|held|queued), publishable, held_reason,
lon, lat (model anchor: sculpt origin = footprint ring vertex-mean, verified in models/model-anchors.json; never NRHP locator point), height_m, min_z=0, max_z=height_m,
geometry_source (overture-footprint|nrhp-polygon|nrhp-point),
bbox {xmin,ymin,xmax,ymax} (GeoParquet covering column),
geometry (WKB), model_blob (large_binary, GLB converted from source glTF;
model_sha256 = source glTF sha), model_format=glb,
model_bytes, model_sha256, model_path,
match_score, match_evidence (JSON), materials_json, provenance_json.

## 3D envelope geometry — choice
GeoParquet geometry is WKB; we encode the 3D envelope as **Polygon Z /
MultiPolygon Z**: Overture footprint outline, every vertex z = total
building height. Plus height_m/min_z/max_z columns and bbox covering for
2D spatial pruning. Rows with no polygon are Point (NRHP point).
CRS EPSG:4326 in geo metadata. This is an envelope, not the model mesh —
mesh is model_blob, placed at lon/lat with height_m scale.

## Rows included
Only finished, publishable, manually built models are published. Held,
queued and unmatched entries remain in the county indexes. For local
inspection, `python3 pipeline/build_geoparquet.py --include-unpublished`
produces a separate file that must not be published.

The builder uses locally cached Overture footprints if available, otherwise
NRHP polygons or points. GitHub-hosted runners do not have that local cache.

## Geographic sorting / range requests (imperative)
- Rows sorted in proper Hilbert curve (xy2d) order over the dataset
  extent (not global lon/lat, not partitioned by state — both wreck
  row-group locality), so row groups are spatially compact.
- Row groups: 32 rows, ZSTD level 19, GLB model blobs (2026-12-28
  efficiency pass: Helena viewport 4.18 MB -> ~0.95 MB estimated
  combined; proper Hilbert alone 1.22 MB at 32 rows).
- Reader fetches row groups nearest the viewport centre first and stops
  once 40 in-viewport models are in hand (the resident-model cap), so
  dense areas do not pull every intersecting group.
- bbox covering column + per-column statistics in footer: readers prune
  row groups by bbox stats before fetching any data pages.

## Browser connector (site/src/geoparquet/)
hyparquet + hyparquet-compressors:
1. asyncBufferFromUrl: Range-fetch footer/metadata only.
2. selectRowGroups(metadata, viewport): bbox-covering stats intersect.
3. parquetReadObjects per selected group, columns pruned; filter
   publishable + exact bbox intersect.
4. GLTFLoader.parse(model_blob) into three.js / MapLibre custom layer
   at lon/lat.
The map fetches models for the viewport at zoom 13.5 or closer (lean
columns only: provenance/match stay in the file, not fetched per
viewport; limit/centre fetch as above), with no manifest or whole-file
catalog. The S3 endpoint must support public range
requests and CORS.

## Build / validate
python3 pipeline/build_geoparquet.py   # needs pyarrow, shapely, pyyaml
Validates blob sha256 == index sha256 during build. Read back with
pyarrow (geo metadata, geometry types, hashes) and DuckDB
(bbox predicate query). Regenerate after any county index change;
never edit parquet directly.

## Deployments
The active workflows are under `.github/workflows/`; the historical copies
under `pipeline/workflows/` are not active.

The parquet workflow runs on relevant changes to `main` or manual dispatch
on `main`. It assumes `arn:aws:iam::812718984223:role/NRHPGithubPublish`
through GitHub OIDC. That role must trust this repository's `main` branch
and allow writing and copying objects in `yetigeolabs-nrhp-usw2` (us-west-2).
The publisher writes `v<date>-<sha8>.parquet`, `latest.parquet` and
`latest.json` to the bucket root, then checks the versioned URL for a 206
response and Parquet footer. Its local `models/parquet-release.json` is not
committed by the workflow.

The site workflow builds and deploys `site/dist` to GitHub Pages on site
changes to `main` or manual dispatch on `main`. Set the repository's Pages
source to **GitHub Actions** and allow deployments to the `github-pages`
environment. The default data URL is:
https://yetigeolabs-nrhp-usw2.s3.us-west-2.amazonaws.com/latest.parquet
Set `VITE_PARQUET_URL` at build time to use a different endpoint.

For browsers to read the file, the S3 objects must be publicly readable and
the bucket must allow cross-origin GET and HEAD requests from the Pages
origin, including range requests. A bucket CORS rule can use the Pages
origin as `AllowedOrigins`, `GET` and `HEAD` as `AllowedMethods`, `Range`
as an `AllowedHeaders` entry, and `Content-Range`, `Accept-Ranges`, and
`Content-Length` as `ExposeHeaders`. Configure public access and CORS in AWS
before deploying; the workflows do not change bucket policies.

For a local publish, install `pyyaml`, `shapely`, `pyarrow`, and `boto3`,
then run `python3 pipeline/build_geoparquet.py` and
`python3 pipeline/publish_s3.py` (dry run). Add `--execute` to upload with
configured AWS credentials.
