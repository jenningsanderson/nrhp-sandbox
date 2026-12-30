---
nrhp_ref: '79002144'
nrhp_refs_all:
- '79002144'
name: University Club
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1225 SW 6th Ave
gers_id: 19c5613d-f2ee-44ff-9a68-0eda26aebb7c
status: finished
publishable: true
held_reason: null
lon: -122.68107682499999
lat: 45.515431516666666
eave_height_m: 12.8
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002144
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002144.py
model_file: models/oregon/multnomah/models-by-gers/19c5613d-f2ee-44ff-9a68-0eda26aebb7c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68107682499999
  lat: 45.515431516666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000c000000dfa63ffb91ab5ec09e66dc2ffac14640776dca7097ab5ec0ba731717fdc14640534f30ad97ab5ec01463f437fcc14640c40776fc97ab5ec026cee561fcc14640174bec3598ab5ec00e78aa8dfbc14640d61643de97ab5ec07f8fb05efbc14640a045008198ab5ec039bb1006f9c146406b77595d98ab5ec06f449cf3f8c1464047b87f1b98ab5ec004d660d0f8c146403bc20e0899ab5ec0f448cd68f5c1464002a5fcff93ab5ec0f5de73bbf2c14640dfa63ffb91ab5ec09e66dc2ffac14640
  bbox:
  - -122.6812153
  - 45.5152201
  - -122.680785
  - 45.5155362
  index_anchor_offset_m: 9.99
---

# 79002144 — University Club

1225 SW 6th Ave, Portland, Multnomah County, Oregon.

Status **finished**. GERS `19c5613d-f2ee-44ff-9a68-0eda26aebb7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002144.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002144 — University Club (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: Jacobean dark-red brick 4st, east 3-bay + south facades cast-stone trim, gabled slate roofs, oriel/slant bays, round-arch entry; photos ext looking NW/west

Model: bespoke `pipeline/manual/79002144.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 729 m2, GERS `19c5613d-f2ee-44ff-9a68-0eda26aebb7c`).
Eave 12.8 m, total 15.4 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/79002144.py`; packet `models/oregon/by-gers/19c5613d-f2ee-44ff-9a68-0eda26aebb7c/model.gltf` +
`metadata.json` (360759 bytes, sha256 a5d119af0d19f912…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: Section 7/photos: gabled slate roofs, not the flat-looking hip slab; main roof rebuilt as a gable with ridge parallel to the front (edge 10) facade, oriel bays/round-arch entry retained.

Regenerated from bespoke `pipeline/manual/79002144.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
