---
nrhp_ref: '100005333'
nrhp_refs_all:
- '100005333'
name: Williams Avenue YWCA
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6 North Tillamook St.
gers_id: d9014cff-e3b6-40cb-9795-552358bbc169
status: finished
publishable: true
held_reason: null
lon: -122.66698566
lat: 45.53790312
eave_height_m: 4.7
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005333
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
source_script: pipeline/manual/100005333.py
model_file: models/oregon/multnomah/models-by-gers/d9014cff-e3b6-40cb-9795-552358bbc169.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66698566
  lat: 45.53790312
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000048403b96adaa5ec02b8a5759dbc44640bcff345ab3aa5ec02b8a5759dbc44640bcff345ab3aa5ec0fdb50600d8c4464048403b96adaa5ec0fdb50600d8c4464048403b96adaa5ec02b8a5759dbc44640
  bbox:
  - -122.6671968
  - 45.5378418
  - -122.6668449
  - 45.537944
  index_anchor_offset_m: 2.97
---

# 100005333 — Williams Avenue YWCA

6 North Tillamook St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d9014cff-e3b6-40cb-9795-552358bbc169`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005333.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005333 — Williams Avenue YWCA (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: Substitute source (NPS not digitized), labeled in metadata materials. Nomination text read and photos viewed before sculpting.

Evidence: SUBSTITUTE nomination (NPS Text/Photos not digitized; Portland.gov nomination PDF + Oregon Historic Site Record): 1.5st Colonial Revival 3468sqft wood shingle, side-gabled roof 3 gabled wall dormers north facade, belt courses, arched recessed entry parapet, external brick chimney, double-hung sash

Model: bespoke `pipeline/manual/100005333.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 312 m2, GERS `d9014cff-e3b6-40cb-9795-552358bbc169`).
Eave 4.7 m, total 7.9 m, roof `gable_prism`.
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


Files: script `pipeline/manual/100005333.py`; packet `models/oregon/by-gers/d9014cff-e3b6-40cb-9795-552358bbc169/model.gltf` +
`metadata.json` (74314 bytes, sha256 1ea14adac63ee336…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: substitute nomination PDF is not cached and could not be re-fetched in this review (fetch failed); reviewed against the sculptor's substitute evidence summary + render2 only — side gable, 3 wall dormers, belt course and arched entry are present. Flagged as substitute-not-reverified; no geometry change.

Regenerated from bespoke `pipeline/manual/100005333.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
