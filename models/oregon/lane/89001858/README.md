---
nrhp_ref: '89001858'
nrhp_refs_all:
- '89001858'
name: Beta Theta Pi Fraternity House, Old
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 379--381 E. 12th Ave.
gers_id: 21b590bc-1d74-4327-a126-eb0ff1f224ff
status: finished
publishable: true
held_reason: null
lon: -123.08698279999999
lat: 44.0468346
eave_height_m: 8.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001858.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001858.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001858
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89001858.py
model_file: models/oregon/lane/models-by-gers/21b590bc-1d74-4327-a126-eb0ff1f224ff.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08698279999999
  lat: 44.0468346
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000fe0ddaab8fc55ec079cc4065fc0546406f8104c58fc55ec058e36c3a0206464055bdfc4e93c55ec017f4de1802064640e449d23593c55ec037ddb243fc054640fe0ddaab8fc55ec079cc4065fc054640
  bbox:
  - -123.087116
  - 44.046761
  - -123.086894
  - 44.046943
  index_anchor_offset_m: 2.62
---

# 89001858 — Beta Theta Pi Fraternity House, Old

379--381 E. 12th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `21b590bc-1d74-4327-a126-eb0ff1f224ff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001858.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001858 — Beta Theta Pi Fraternity House, Old (Eugene)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Craftsman foursquare weatherboard south-facing, full-height basement, compatible 1930s north 2st addition within footprint, full front porch, tall brick chimney; photo south elevation ca1910

Model: bespoke `pipeline/manual/89001858.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 342 m2, GERS `21b590bc-1d74-4327-a126-eb0ff1f224ff`).
Eave 8.2 m, total 11.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: south porch faced away, hip shallow; camera SE 3/4, ridge raised to photo pitch. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89001858.py`; packet `models/oregon/by-gers/21b590bc-1d74-4327-a126-eb0ff1f224ff/model.gltf` +
`metadata.json` (181238 bytes, sha256 9ca627df080e…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: front hipped dormer buried, full porch postless, crescent/three-sided bay missing; wide dormer, round-column porch, bay and modillion band added.

Regenerated from bespoke `pipeline/manual/89001858.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
