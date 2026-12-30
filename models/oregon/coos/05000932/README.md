---
nrhp_ref: 05000932
nrhp_refs_all:
- 05000932
name: Hotel North Bend
state: oregon
county: Coos
county_slug: coos
city: North Bend
address: 768 Virginia St.
gers_id: 178b1272-38df-475a-9e48-296bb0d4a56b
status: held
publishable: false
held_reason: 'Footprint merged/oversize: 2991m2 block polygon vs documented 60x105ft (~585m2) hotel; model
  sculpted at documented scale at SE corner, needs rematch'
lon: -124.2245766
lat: 43.4070895
eave_height_m: 16.9
total_height_m: 18.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000932.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000932.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000932
quality:
  verdict: held
  held_reason: 'Footprint merged/oversize: 2991m2 block polygon vs documented 60x105ft (~585m2) hotel;
    model sculpted at documented scale at SE corner, needs rematch'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: area 2991m2 vs documented ~585m2; dims 61.6x72.5m vs 32.0x18.3m
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05000932.py
model_file: models/oregon/coos/models-by-gers/178b1272-38df-475a-9e48-296bb0d4a56b.gltf
index: models/oregon/coos/index.yaml
---

# 05000932 — Hotel North Bend

768 Virginia St., North Bend, Coos County, Oregon.

Status **held** — held: Footprint merged/oversize: 2991m2 block polygon vs documented 60x105ft (~585m2) hotel; model sculpted at documented scale at SE corner, needs rematch. GERS `178b1272-38df-475a-9e48-296bb0d4a56b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000932.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

area 2991m2 vs documented ~585m2; dims 61.6x72.5m vs 32.0x18.3m

## Gaps

- HELD: queue footprint 2991m2/61.6x72.5m merges whole block vs documented ~585m2/18.3x32.0m; model at documented scale at footprint SE corner, rematch required before publishing
- Mezzanine hidden from exterior not modeled; vinyl replacement windows shown as original triple sash; sign/lattice recess infill simplified

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000932 Hotel North Bend — manual review**

- Verdict: **HELD**; GERS `178b1272-38df-475a-9e48-296bb0d4a56b`; script `pipeline/manual/05000932.py`
- Model: `models/oregon/by-gers/178b1272-38df-475a-9e48-296bb0d4a56b/model.gltf` (450719 bytes, 3088 tris, eave 16.9m total 18.85m, held=True)
- Sources: Text S7 read; Photos PDF pp.1,3,5,7 rendered and VIEWED (SE, sign, S commercial entrance, long facade).
- Renders: render1, render2 (iterations=2)

### Evidence
1922 Tudor Revival concrete 5st, 60x105ft ground, upper ell 38/28ft, parapet roofs+lower NW roof, S7/E3 arched bays, corner pediment parapets, crenellations, plain N/W

### Iteration (render vs photo)
Render1 az215 showed inner ell/lower roof and full lower slab banded S facade -> az35 SE photo view, lower slab restricted to NW quadrant. Render2 viewed.

### Gaps / held
HELD footprint merged block 2991m2/61.6x72.5m vs documented ~585m2/32x18.3m; model at documented scale at SE corner, rematch required. Mezzanine/sign/lattice simplified

### Independent review (iteration 3, 2026-12-27) — reviewer did NOT sculpt
- Verdict: **HELD (preserved)**; held=True (preserved, no demote/promote)
- Sources re-read/viewed: cache Text S7 read; Photos pp.1/3/5/7 viewed. Render2, script, REVIEW, metadata checked.
- Largest discrepancy fixed: Upper windows were paired and corner projections had pyramid caps; changed to TRIPLE narrow windows per bay (Photos pp.1/7), tall arched pediment corner screens with arched openings + pronounced crenellation merlons (Text S7 'pediment mirroring flattened arches'), wider flattened ground arches, bank door narrowed within centre E arch.
- Rerun `python3 pipeline/manual/05000932.py 3` -> render3 VIEWED; fix reads correctly in render3 (far-side openings showing through roof in oblique painter render are a preview artifact, not geometry).
- Model now 569392 bytes, 3912 tris, eave 16.9m total 18.85m. Metadata iterations=3, renders 1-3, independentReview recorded. No manifest/progress/NPS touched.
