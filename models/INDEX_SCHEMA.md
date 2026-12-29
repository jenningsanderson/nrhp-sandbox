# County index schema — nrhp-county-index/v1

Source of truth (Jennings, 2026-12-28):

```
models/<state>/<county_slug>/index.yaml
models/<state>/<county_slug>/<NRHP_REF>/sculpt.py + README.md  (code, in git)
models/<state>/<county_slug>/models-by-gers/<GERS_ID>.gltf     (not in git)
```

Per-ref `README.md` front matter (name/city/address/GERS/status/lon-lat/
heights/materials links/quality/judge summary) is generated from the county
index by `pipeline/migrate_layout.py`; the index remains authoritative for
NRHP ref -> GERS. Entries with no sculpt script (queued/unmatched, held
census entries with no defensible footprint) have no per-ref directory.

County slug is snake_case (`lewis_and_clark`, `miami_dade`, `st_johns`).
One model file per GERS ID, in its primary county only. Multi-county
properties list other counties in `alsoInCounties`; the file is not duplicated.

## index.yaml

```yaml
schema: nrhp-county-index/v1
state: oregon
county: Marion
countySlug: marion
counts: {entries, finished, held, queued, publishableRefs}
models:            # keyed by GERS ID
  <GERS_ID>:
    gersId: <GERS_ID>
    nrhpRefs: [...]          # all refs sharing this GERS/model
    status: finished|held|queued
    publishable: true|false  # == (status == finished)
    held: true|false
    heldReason: ...|null
    heldRefs: [...]          # shared refs held while another ref is finished
    county: Marion
    countySlug: marion
    alsoInCounties: []
    modelFile: models-by-gers/<GERS_ID>.gltf|null
    modelPath: models/oregon/marion/models-by-gers/<GERS_ID>.gltf|null
    bytes: int|null
    sha256: hex|null
    web: [...]               # legacy per-ref web metadata (lon/lat/name); not a catalog
    metadata: {...}          # full original packet metadata, verbatim:
                             # nrhp, model, provenance/materials, match
                             # evidence, synthesis, review, gaps
```

## Status semantics (pipeline: finished vs not)

- `finished` — manual model exists, independently reviewed, publishable.
  Published in the GeoParquet (the only catalog).
- `held` — model file exists but must NOT publish as sited (wrong/merged/
  oversize footprint). `heldReason` required. Excluded from publication.
- `queued` — matched, no manual model yet (`modelFile: null`).
  Florida is currently all queued. Next pipeline work reads every
  `models/*/*/index.yaml`, takes `status != finished`, and queues by
  held (rematch first) then queued.

Shared GERS: one entry, one file, multiple `nrhpRefs`; per-ref outcomes in
`web` (publishable) vs `heldRefs`. Three Oregon entries carry a stale held
flag in `metadata` for a different ref — `status`/`heldRefs`/`staleHeldReason`
at entry level win over `metadata.held`.

## Tooling

```
python3 pipeline/county_index.py validate   # YAML, files, hashes, counts
# No web manifest exists or is generated: GeoParquet is the only catalog.
```
