---
nrhp_ref: '88001037'
nrhp_refs_all:
- '88001037'
name: Williams, C. S., House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1973 Garden Ave.
gers_id: 1808dee8-3c8d-40cb-895d-3d2e63ed18ca
status: finished
publishable: true
held_reason: null
lon: -123.0628523857143
lat: 44.04659554285714
eave_height_m: 3.7
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001037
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
source_script: pipeline/manual/88001037.py
model_file: models/oregon/lane/models-by-gers/1808dee8-3c8d-40cb-895d-3d2e63ed18ca.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.0628523857143
  lat: 44.04659554285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002d16d05504c45ec0878ca262f705464062516c6006c45ec0a4fb3905f9054640a3f8421207c45ec09fa05e3af7054640329fbd4406c45ec0acf2f395f6054640bbb0daa106c45ec03b6b5ca4f5054640c22e2f6505c45ec0a76906a7f40546402d16d05504c45ec0878ca262f7054640
  bbox:
  - -123.0629316
  - 44.0465287
  - -123.0627646
  - 44.046662
  index_anchor_offset_m: 0.9
---

# 88001037 — Williams, C. S., House

1973 Garden Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `1808dee8-3c8d-40cb-895d-3d2e63ed18ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001037.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001037 — Williams, C. S., House (Eugene)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Tudor English Cottage 1.5st stucco concrete block, L plan dining projecting north octagonal, steep L roof ridge E-W 3 inset gable dormers false half-timber, jerkinhead south leg, south front Garden Ave, 6-light casements pairs, tall stair window east. Photos SW/SE steep roof dormers white stucco

Model: bespoke `pipeline/manual/88001037.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 105 m2, GERS `1808dee8-3c8d-40cb-895d-3d2e63ed18ca`).
Eave 3.7 m, total 7.8 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: inset gable dormers reseated after floating render1.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/88001037.py`; packet `models/oregon/by-gers/1808dee8-3c8d-40cb-895d-3d2e63ed18ca/model.gltf` +
`metadata.json` (46851 bytes, sha256 dbf4608d4b88ec3f…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/88001037.py`: inset gable dormers were holes in the steep roof slope; added front gablet dormer over the entrance and arched entry. Regenerated; render3 viewed (render3). Verdict: Publishable.
