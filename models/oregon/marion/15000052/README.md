---
nrhp_ref: '15000052'
nrhp_refs_all:
- '15000052'
name: Adams, Louise, House
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 401 Main St.
gers_id: 9b1d9468-e7a1-439b-a069-f39070ff3cfc
status: finished
publishable: true
held_reason: null
lon: -122.78586759999999
lat: 45.00337894285714
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000052
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/15000052.py
model_file: models/oregon/marion/models-by-gers/9b1d9468-e7a1-439b-a069-f39070ff3cfc.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.78586759999999
  lat: 45.00337894285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000cd8a4dd04bb25ec0048e041a6c80464040c2306049b25ec02159c0046e804640f8b072c34ab25ec073d5e18d71804640b517d1764cb25ec03e80a03770804640cd2b8d4e4cb25ec0503349d16f80464067edb60b4db25ec068bdce3c6f804640cd8a4dd04bb25ec0048e041a6c804640
  bbox:
  - -122.7859525
  - 45.003299
  - -122.7857285
  - 45.0034654
  index_anchor_offset_m: 2.16
---

# 15000052 — Adams, Louise, House

401 Main St., Silverton, Marion County, Oregon.

Status **finished**. GERS `9b1d9468-e7a1-439b-a069-f39070ff3cfc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000052.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**15000052 — Adams, Louise, House (Silverton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text PDF with embedded photos (Photos PDF not digitized/placeholder); Section 7 read and embedded photos viewed.

Evidence: Sec7: 1.5st Craftsman side-gable jerkinhead bungalow lap siding, centered octagonal front porch, NW front, wide eaves, 2 brick chimneys; embedded photo pale house jerkinhead (Photos PDF placeholder)

Model: bespoke `pipeline/manual/15000052.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 178 m2, GERS `9b1d9468-e7a1-439b-a069-f39070ff3cfc`).
Eave 3.9 m, total 6.6 m, roof `gable`, floors/opening rows 2,
front azimuth ~331deg. Features written in script: octporch, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/15000052.py`; packet `models/oregon/by-gers/9b1d9468-e7a1-439b-a069-f39070ff3cfc/model.gltf` +
`metadata.json` (90387 bytes, sha256 e60b46d8141d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/15000052-Text.pdf`), embedded Text-PDF photos viewed (Photos PDF placeholder/not digitized), render2 compared with photo/text.
Largest discrepancy fix: mint wall color and flattened octagon porch were wrong vs embedded photos (white lap siding, octagonal porch with hip roof, jerkinhead); wall recolored white, octagon porch raised with posts/rail and jerkinhead eave clips added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
