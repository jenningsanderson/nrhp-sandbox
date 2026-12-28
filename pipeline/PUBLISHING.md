# Publishing protocol — nrhp_buildings.parquet (Jennings 2026-12-28)

## Source of truth vs distribution
- Source of truth: `models/<state>/<county>/index.yaml` + model files
  `models/<state>/<county>/models-by-gers/<GERS_ID>.gltf` (only copy in git).
- Distribution artifact (generated, never hand-edited):
  `models/nrhp_buildings.parquet` — valid GeoParquet 1.1.0, one row per
  county-index entry (GERS), model embedded as blob.
- `manifest-web.json` is the slim web index the current map loads
  (name/city/lon/lat/height/path per publishable ref); parquet supersedes it
  for bulk/spatial use, map migrates via range connector below.

## Schema
gers_id, nrhp_refs[], name, state, county, city, address,
status (finished|held|queued), publishable, held_reason,
lon, lat (footprint centroid), height_m, min_z=0, max_z=height_m,
geometry_source (overture-footprint|nrhp-polygon|nrhp-point),
bbox {xmin,ymin,xmax,ymax} (GeoParquet covering column),
geometry (WKB), model_blob (large_binary, raw glTF), model_format=gltf,
model_bytes, model_sha256, model_path,
match_score, match_evidence (JSON), materials_json, provenance_json.

## 3D envelope geometry — choice
GeoParquet geometry is WKB; we encode the 3D envelope as **Polygon Z /
MultiPolygon Z**: Overture footprint outline, every vertex z = total
building height. Plus height_m/min_z/max_z columns and bbox covering for
2D spatial pruning. 6 rows with no footprint are Point (NRHP point).
CRS EPSG:4326 in geo metadata. This is an envelope, not the model mesh —
mesh is model_blob, placed at lon/lat with height_m scale.

## Rows included
All index entries: finished + held carry model_blob (held publishable=false,
held_reason set — consumers MUST filter publishable), queued (Florida)
blob null, geometry = footprint if matched. Unmatched census entries
(no GERS) are not rows yet; they live in county index only.

## Geographic sorting / range requests (imperative)
- Rows sorted Hilbert curve order of footprint centroid, within state
  partition (state, hilbert) so row groups are spatially compact.
- Row groups: 64 rows — small enough that a city viewport fetches a few
  groups, large enough footer stays modest. ZSTD level 9.
- bbox covering column + per-column statistics in footer: readers prune
  row groups by bbox stats before fetching any data pages.
- Result: 3,174 rows, 34 MB parquet vs 475 MB raw glTF (2,171 blobs).

## Browser connector (site/parquet-connector.js)
hyparquet + hyparquet-compressors:
1. asyncBufferFromUrl: Range-fetch footer/metadata only.
2. selectRowGroups(metadata, viewport): bbox-covering stats intersect.
3. parquetReadObjects per selected group, columns pruned; filter
   publishable + exact bbox intersect.
4. GLTFLoader.parse(model_blob) into three.js / MapLibre custom layer
   at lon/lat.
Tested locally vs HTTP range server: Helena viewport
(-112.1..-111.9, 46.5..46.7) => 41 models, subset of row groups,
range bytes << full file (see build report). Python http.server does NOT
honor Range (full GET fallback) — production server must.
GitHub Pages: `Accept-Ranges: bytes` confirmed on
jenningsanderson.com/nrhp-sandbox (Fastly), CORS `*`. Range requests
against Pages should work; verify 206 on the parquet URL after push.

## Build / validate
python3 pipeline/build_geoparquet.py   # needs pyarrow, shapely, pyyaml
Validates blob sha256 == index sha256 during build. Read back with
pyarrow (geo metadata, geometry types, hashes) and DuckDB
(bbox predicate query). Regenerate after any county index change;
never edit parquet directly.

## S3 publishing (Jennings approved 2026-12-28)
Parquet lives on S3, not git (34 MB rewritten per publish; national ~1 GB).
Git keeps county indexes, model files, builder, connector, schema, and
`models/parquet-release.json` (url/version/sha256 of current release).

Bucket: s3://yetigeolabs-usw2/nrhp/ (us-west-2, Jennings, exists 2026-12-28).
Defaults in publish_s3.py/connector: bucket yetigeolabs-usw2, prefix nrhp,
public URL https://yetigeolabs-usw2.s3.us-west-2.amazonaws.com/nrhp/latest.parquet
NOTE 2026-12-28: public HEAD on nrhp/latest.parquet and nrhp/nrhp_buildings.parquet
returned 403 — file present per Jennings but not public-readable yet. Enable:
  aws s3api put-bucket-cors --bucket yetigeolabs-usw2 --cors-configuration file://pipeline/s3-cors.json
  # disable Block Public Access for policy, then:
  aws s3api put-bucket-policy --bucket yetigeolabs-usw2 --policy file://pipeline/s3-bucket-policy.json
  aws s3api put-bucket-versioning --bucket yetigeolabs-usw2 --versioning-configuration Status=Enabled

Publish (dry-run default):
  export AWS_PROFILE=... AWS_REGION=us-west-2  # bucket/prefix defaulted
  python3 pipeline/build_geoparquet.py
  python3 pipeline/publish_s3.py            # dry-run: keys, version, sha256
  python3 pipeline/publish_s3.py --execute  # upload + verify 206/PAR1, writes models/parquet-release.json
  git add models/parquet-release.json && git commit && git push

Keys: nrhp/v<date>-<sha8>.parquet (immutable, 1y cache),
nrhp/latest.parquet + latest.json (5m cache). Map connector
reads latest.json or pins versioned URL from parquet-release.json.

CloudFront (optional, recommended at scale): origin = bucket (OAC or public),
cache policy respect origin Cache-Control, forward Range header, compress OFF
(parquet already ZSTD; Range + gzip breaks offsets), CORS response headers
policy mirroring s3-cors.json. Set NRHP_PUBLIC_BASE=https://<dist>.cloudfront.net
before publish so latest.json/release URLs use CDN.


## Published parquet = hand-built models only (Jennings 2026-12-28)
`nrhp_buildings.parquet` / S3 `latest.parquet` includes ONLY entries with
`status=finished`, `publishable=true`, `manual=true` (bespoke sculpted).
Held, queued, and unmatched records are excluded from the published file;
they remain in county `index.yaml`. For local inspection of everything,
`python3 pipeline/build_geoparquet.py --include-unpublished` writes a
separate `models/nrhp_buildings_unpublished.parquet` — never publish that.

## Automatic build + S3 publish on models/** changes
Workflow file prepared at `pipeline/workflows/publish-parquet-s3.yaml`.
Muse's GitHub App lacks Workflows permission, so Jennings lands it:
copy to `.github/workflows/publish-parquet-s3.yaml`, commit, push.
It triggers on push to main with paths `models/**` (plus pipeline builder
paths and manual dispatch), builds the manual-only parquet, and runs
`publish_s3.py --execute` using AWS OIDC role assumption
(`secrets.AWS_ROLE_ARN`, region us-west-2, bucket yetigeolabs-nrhp-usw2).
No long-lived AWS keys. The existing publish-s3 workflow (site+manifests)
remains separate; this one owns the parquet.
