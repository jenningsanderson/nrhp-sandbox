---
nrhp_ref: '86001391'
nrhp_refs_all:
- '86001391'
name: Young, Andrew, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 3720 Duane Ave.
gers_id: 66aa2a8a-3698-4287-85c7-4980aa901f91
status: finished
publishable: true
held_reason: null
lon: -123.80082222000001
lat: 46.19272476
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001391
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
source_script: pipeline/manual/86001391.py
model_file: models/oregon/clatsop/models-by-gers/66aa2a8a-3698-4287-85c7-4980aa901f91.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.80082222000001
  lat: 46.19272476
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000e5f7ec6f3ff35ec0d2e4620cac1847408570164042f35ec07e9e5099ac184740c68db68542f35ec0fcb1fff0a918474027158db53ff35ec0bb383b63a9184740e5f7ec6f3ff35ec0d2e4620cac184740
  bbox:
  - -123.8009352
  - 46.1926693
  - -123.8007469
  - 46.1927673
  index_anchor_offset_m: 1.61
---

# 86001391 — Young, Andrew, House

3720 Duane Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `66aa2a8a-3698-4287-85c7-4980aa901f91`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001391.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86001391 — Young, Andrew, House (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1.5st vernacular Gothic weatherboard rectangle E-W gable comp shingles, south front dominant veranda square posts jigsaw brackets balustrade, falsefront east kitchen wing pent roof, 4/4 sash; photos west+south, south front

Model: bespoke `pipeline/manual/86001391.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 122 m2, GERS `66aa2a8a-3698-4287-85c7-4980aa901f91`).
Eave 3.9 m, total 6.6 m, roof `gable_prism`.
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


Files: script `pipeline/manual/86001391.py`; packet `models/oregon/by-gers/66aa2a8a-3698-4287-85c7-4980aa901f91/model.gltf` +
`metadata.json` (45635 bytes, sha256 6c77d03042c8bda0…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: E-W gable prism overshot the veranda front; rebuilt footprint-following gable, falsefront kitchen wing retained.

Regenerated from bespoke `pipeline/manual/86001391.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
