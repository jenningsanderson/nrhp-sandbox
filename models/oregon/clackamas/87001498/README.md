---
nrhp_ref: '87001498'
nrhp_refs_all:
- '87001498'
name: Broetje, John F. and John H., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oak Grove
address: 3101 S.E. Courtney Rd.
gers_id: d5651bff-94e0-4e31-b462-ade37ac944be
status: held
publishable: false
held_reason: Footprint 476m2/37.9x23.4m far oversize vs 2st house+tower; merges adjacent mass/winery-era
  building, needs rematch/split
lon: -122.6309474
lat: 45.4229289
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001498
quality:
  verdict: held
  held_reason: Footprint 476m2/37.9x23.4m far oversize vs 2st house+tower; merges adjacent mass/winery-era
    building, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/87001498.py
model_file: models/oregon/clackamas/models-by-gers/d5651bff-94e0-4e31-b462-ade37ac944be.gltf
index: models/oregon/clackamas/index.yaml
---

# 87001498 — Broetje, John F. and John H., House

3101 S.E. Courtney Rd., Oak Grove, Clackamas County, Oregon.

Status **held** — held: Footprint 476m2/37.9x23.4m far oversize vs 2st house+tower; merges adjacent mass/winery-era building, needs rematch/split. GERS `d5651bff-94e0-4e31-b462-ade37ac944be`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001498.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001498 — Broetje, John F. and John H., House (Oak Grove)**

Verdict: HELD — do not publish as sited (pending separate reviewer)
Held reason: Footprint 476m2/37.9x23.4m far oversize vs 2st house+tower; merges adjacent mass/winery-era building, needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne vernacular farmhouse 1890, 2st frame intersecting gable, drop siding 1st/staggered shingles 2nd, south full porch hip roof tapered columns, polygonal bay+gabled above, east 2 gabled volumes+recessed porch, dominant 4-story water tower north end 1909 battered shingled top. Photos south porch/gable, west tower

Model: bespoke `pipeline/manual/87001498.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 476 m2, GERS `d5651bff-94e0-4e31-b462-ade37ac944be`).
Eave 6.4 m, total 9.8 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof form/centering, feature placement, chimney/dormer seating, band/porch proportions checked against photos and adjusted.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87001498.py`; packet `models/oregon/by-gers/d5651bff-94e0-4e31-b462-ade37ac944be/model.gltf` +
`metadata.json` (197249 bytes, sha256 b61edf5bd59e20c5…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/87001498.py`: four-story water tower was a token box behind the merged footprint; enlarged battered tower mass and columned south porch. Still held for rematch/split. Regenerated; render3 viewed (render3). Verdict: HELD — Footprint 476m2/37.9x23.4m far oversize vs 2st house+tower; merges adjacent mass/winery-era building, needs rematch/split.
