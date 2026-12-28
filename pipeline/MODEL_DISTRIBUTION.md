> Historical prototype numbers (650-model Montana test, 2026-12-17). Current counts in README.

# Model distribution: GeoParquet blobs (proposed 2026-12-17)

Jennings: keep transparency of by-GERS packets, reduce distribution cumbersomeness.
Proposal: packets remain source of truth in repo; distribution is generated
GeoParquet with model blobs, geospatially sorted.

## Schema (one row per building)
gers_id, nrhp_ref, name, geometry (Point, GeoParquet 1.1), bbox struct
(xmin/ymin/xmax/ymax, covering metadata), manual bool, total_height_m,
eave_height_m, triangles, model_format ('glb'), model (binary blob),
provenance (JSON: sources, evidence, review status, sha256), overture_release,
model_version, updated_at.

## Sorting / layout
- Hilbert-curve order on centroid (Overture-style), so spatial queries and
  row-group pruning work; bbox covering columns enable predicate pushdown.
- Row groups ~512-2048 for bulk/analytics; smaller (64) tested.
- ZSTD compression. Montana test (650 models, 21.4 MB raw glTF text):
  ZSTD parquet 2.10 MB, gzip 3.56 MB, snappy 5.74 MB, uncompressed 21.5 MB.
  glTF text is base64 buffers; GLB binary blobs should shrink further and
  avoid base64 overhead. Draco/meshopt geometry compression to evaluate.
- Partition by state (or Hilbert tile) at national scale: ~69k manual models
  at Whitefish size (~0.5 MB glTF, less as GLB+ZSTD) is tens of GB raw;
  partitioning + range reads essential. Do not extrapolate placeholder sizes.

## Consumption
- Bulk/analytics: DuckDB / pyarrow, predicate on bbox/gers_id, httpfs range reads.
- Web map single-model fetch: parquet row-group range fetch (hyparquet /
  parquet-wasm) works if row groups small and sorted, but PMTiles/3D Tiles
  remain better for tile-based rendering. Hybrid: GeoParquet = canonical
  distribution + archive; PMTiles/3D Tiles generated from it for web.
- Transparency: every blob row carries provenance JSON + sha256; by-GERS
  packet (metadata/README/TASK/sources/model) remains inspectable source;
  parquet is a generated artifact, reproducible from packets, versioned.

## Open
GLB conversion, Draco vs meshopt, row-group size, partition scheme,
hosting (GitHub release vs S3), browser range-fetch prototype.

## Prior art (checked 2026-12-17)
- OGC 3D Tiles 1.1: tileset.json + GLB tiles, LOD; .3tz archive. MapLibre via
  deck.gl Tile3DLayer / maplibre-gl-three custom layer. Standard, heavyweight.
- Esri I3S / .slpk scene layer packages.
- FlatCityBuf: CityJSON FlatBuffers + Hilbert spatial index + HTTP range.
- PMTiles: vector/raster standard; 3D model archives are niche experiments
  (e.g. ImmersiveMapWeb PMTiles model archive; cesium-pmtiles packing
  3D Tiles files into PMTiles shards for range streaming).
- GeoParquet: geometry WKB/native only; no model-blob convention found.
Conclusion: parquet->MapLibre model adapter would be ours: hyparquet range
reads + viewport bbox -> row groups -> GLB blobs -> three.js custom layer.
Schema convention, not new wire format.
Principle (Jennings 2026-12-17): not for every building — historic buildings
and structures stand out; ordinary buildings stay quiet extrusions. Discrete
landmarks, not continuous city mesh; that is why parquet blobs beat 3D Tiles here.
