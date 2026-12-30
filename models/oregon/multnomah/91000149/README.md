---
nrhp_ref: '91000149'
nrhp_refs_all:
- '91000149'
name: Prager--Lombard House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2032 NW. Everett St.
gers_id: 3ccbffba-5ebe-409a-89df-0304052f3231
status: finished
publishable: true
held_reason: null
lon: -122.6931248642857
lat: 45.524735292857144
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000149
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000149.py
model_file: models/oregon/multnomah/models-by-gers/3ccbffba-5ebe-409a-89df-0304052f3231.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6931248642857
  lat: 45.524735292857144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e0000005992f2495dac5ec06dc669882ac346406585c7235dac5ec04a1e99582ac34640188c5b165dac5ec0da6e27b627c3464044030c2659ac5ec098dbbddc27c34640431a153859ac5ec0de4d017a2bc3464084903d8c5aac5ec025146c6d2bc34640c651b9895aac5ec0a90c2dfc2ac34640f487669e5cac5ec0205734e72ac34640773870bd5cac5ec0e4f6cb272bc34640000572e45cac5ec0556af6402bc3464024ad42145dac5ec03d2828452bc34640d0f302475dac5ec0023e89192bc3464071ebc9575dac5ec043a3e0ce2ac346405992f2495dac5ec06dc669882ac34640
  bbox:
  - -122.6931972
  - 45.5246494
  - -122.6929412
  - 45.5247643
  index_anchor_offset_m: 6.8
---

# 91000149 — Prager--Lombard House

2032 NW. Everett St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3ccbffba-5ebe-409a-89df-0304052f3231`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000149.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000149 — Prager--Lombard House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne 1890, 2.5st asymmetrical, 2st tower NW corner conical roof, imbricated shingles, carved trim, boxed bays south/north(west in photos), horizontal siding/shingles/stucco frieze, steeply pitched multiple gables gable dormer, 1/1 sash pairs/triplets curved in tower, north main entrance brick facing 1922, south porch, chimney west gable. Photos west tower+front gable, south/east bays

Model: bespoke `pipeline/manual/91000149.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 216 m2, GERS `3ccbffba-5ebe-409a-89df-0304052f3231`).
Eave 7.2 m, total 10.6 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: NW tower moved to footprint NW corner after render1 misplacement.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/91000149.py`; packet `models/oregon/by-gers/3ccbffba-5ebe-409a-89df-0304052f3231/model.gltf` +
`metadata.json` (112986 bytes, sha256 a832e4c028c3262b…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/91000149.py`: NW tower conical roof was swallowed by the main gable prism; raised tower and cone clear of the roof and added the boxed front bay. Regenerated; render3 viewed (render3). Verdict: Publishable.
