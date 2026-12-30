---
nrhp_ref: 08001182
nrhp_refs_all:
- 08001182
name: Bohnsen Cottages
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1918-1926 SW. Elm St. and 2412-2416 SW. Vista Ave.
gers_id: f9a26c8c-3559-4370-8ff1-c7d44c80599f
status: finished
publishable: true
held_reason: null
lon: -122.69863032222221
lat: 45.50967457777778
eave_height_m: 3.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001182
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/08001182.py
model_file: models/oregon/multnomah/models-by-gers/f9a26c8c-3559-4370-8ff1-c7d44c80599f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69863032222221
  lat: 45.50967457777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000449550b0b5ac5ec0348463963dc1464025e99ac9b7ac5ec081ed60c43ec1464031c2ca57b8ac5ec07c6473d53cc1464020eae346b6ac5ec017b9a7ab3bc1464032f9b028b6ac5ec058045a153cc146402693aef4b5ac5ec0ffd2fdf73bc14640df420d95b5ac5ec08d2b89473dc1464050cd40c0b5ac5ec0d51f065f3dc14640449550b0b5ac5ec0348463963dc14640
  bbox:
  - -122.6987514
  - 45.5096335
  - -122.6985829
  - 45.509728
  index_anchor_offset_m: 2.87
---

# 08001182 — Bohnsen Cottages

1918-1926 SW. Elm St. and 2412-2416 SW. Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f9a26c8c-3559-4370-8ff1-c7d44c80599f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001182.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08001182 — Bohnsen Cottages (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Five 1st Spanish Colonial Revival stucco cottages 1926, low tile hip/gable roofs, garages below slope; photo street row, model is matched single cottage only

Model: bespoke `pipeline/manual/08001182.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 80 m2, GERS `f9a26c8c-3559-4370-8ff1-c7d44c80599f`).
Eave 3.6 m, total 5.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
Complex/estate: only the matched building is modelled.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
tile hip and arched entry weak; porch and arch added, complex caveat in gaps. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/08001182.py`; packet `models/oregon/by-gers/f9a26c8c-3559-4370-8ff1-c7d44c80599f/model.gltf` +
`metadata.json` (49443 bytes, sha256 bebe4f1183b9…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/08001182-Text.pdf`), nomination photos viewed (`08001182-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: porch/arch reduced to single-cottage scale, chimney added, azimuth to street front; complex caveat retained (matched single cottage only). Regenerated bespoke script (no procedural generator), render3 saved: render3.
