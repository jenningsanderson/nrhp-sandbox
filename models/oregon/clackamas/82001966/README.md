---
nrhp_ref: '82001966'
nrhp_refs_all:
- '82001966'
name: Babcock, Charles C., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 1214 Washington St.
gers_id: c5a0c780-80c9-40ae-b3d1-d3c8d6ef2a6c
status: finished
publishable: true
held_reason: null
lon: -122.60064295
lat: 45.36035227
eave_height_m: 6.1
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001966.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001966.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001966
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved
    (no demotion). independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82001966.py
model_file: models/oregon/clackamas/models-by-gers/c5a0c780-80c9-40ae-b3d1-d3c8d6ef2a6c.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60064295
  lat: 45.36035227
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000492bbea170a65ec04ee6c4c320ae464007509d5871a65ec01310937021ae464007c3cab271a65ec0efc3e68821ae4640dd40817772a65ec0ae08a3fe1fae4640ae32ae1372a65ec03d39549d1fae4640c6a28e3372a65ec06157ee601fae46407a3fc9786fa65ec0aab3ffa61cae464086f01e566ea65ec008ca6dfb1eae4640c05ebc7a70a65ec0c5ba021b21ae4640492bbea170a65ec04ee6c4c320ae4640
  bbox:
  - -122.6007365
  - 45.3602494
  - -122.6004844
  - 45.3603984
  index_anchor_offset_m: 4.26
---

# 82001966 — Babcock, Charles C., House

1214 Washington St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `c5a0c780-80c9-40ae-b3d1-d3c8d6ef2a6c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001966.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Siding colour inferred (B&W photos; medium grey-green w/ white trim); cross-gable positions from photos/text, footprint includes porches/bays so plan is footprint-rooted not 25x55 rectangle

## Judge / review summary

Review verdicts: Verdict: publishable. | Verdict: publishable, held=false preserved (no demotion). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82001966 Charles C. Babcock House, Oregon City — manual review**

Sources: nomination Text+Photos cache read/viewed. Footprint rotated NW-SE, front NW, includes porches/bays vs 25x55ft body — publishable.
Model: Queen Anne shiplap, rock foundation, steep front+side cross gables w/ shingle ends/ornament band, rear 1.5-story clipped-gable wing, front shed porch w/ pediment/posts/lattice, polygonal front bay, 2-story NE bay, side/rear porches, library hood, 2 chimneys, tall 1/1 sash.
Render1: rear wing tray parapet, viewpoint side-on, chimney dominating. Fix: eave trim front-block only, rear overlay+hip covers wall top, AZ215, chimney moved/narrowed.
Render2 vs photo: front gable/porch/bay match. Gaps: siding colour inferred, cross-gable positions photo-derived.
Verdict: publishable.

### Independent review (iteration 3)
Reviewer did not sculpt original. Re-read cached nomination Text, viewed cached Photos (first 3 photo pages), render2, script and metadata.
Largest discrepancy: Front facade blank above porch (missing 2nd-floor sash) and ornament band was a blank white bar; gable/chimney colours too flat/red vs photos.
Fix: Added front 2nd-floor sash pair, segmented Eastlake ornament band, darker shingle gable material, narrowed/darkened exterior chimney. Reran script with render3 and viewed render3.
Render3: steep front gable+ornament, upper sash, porch pediment/door, polygonal bay read. Remaining: siding colour inferred, cross-gable/porch positions photo-derived, painter artifacts on side porches.
Verdict: publishable, held=false preserved (no demotion).
