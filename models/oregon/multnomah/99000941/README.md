---
nrhp_ref: '99000941'
nrhp_refs_all:
- '99000941'
name: Jensen Investment Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2500 NE Martin Luther King Jr. Blvd.
gers_id: 305fbbad-1139-4900-b229-0d17159dbd7b
status: finished
publishable: true
held_reason: null
lon: -122.661308
lat: 45.5406016
eave_height_m: 5.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000941.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000941.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000941
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/99000941.py
model_file: models/oregon/multnomah/models-by-gers/305fbbad-1139-4900-b229-0d17159dbd7b.gltf
index: models/oregon/multnomah/index.yaml
---

# 99000941 — Jensen Investment Company Building

2500 NE Martin Luther King Jr. Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `305fbbad-1139-4900-b229-0d17159dbd7b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000941.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Jensen Investment Company Building (99000941) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 1st Art Deco poured-concrete flat roof 17ft, W storefront 3 bays+SW octagonal corner, square columns transoms, parapet motifs, photo W/SW corner
- Model: 1 modelled floors, eave 5.2 m, total 5.6 m, flat roof, principal-facade azimuth 270°
- Root: Overture footprint/GERS `305fbbad-1139-4900-b229-0d17159dbd7b`, footprint area 408 m², queue height None m / floors None, match score 79.5 (medium), NRHP point distance 1.3 m
- Bespoke features: storefront; crests(b,FRONT,EAVE,4)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/99000941.py`, render1, render2, `models/oregon/by-gers/305fbbad-1139-4900-b229-0d17159dbd7b/model.gltf`, `models/oregon/by-gers/305fbbad-1139-4900-b229-0d17159dbd7b/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: storefront bay rhythm tightened to 3 W bays + SW octagonal corner, parapet band added per Sec7/photo1. Regenerated bespoke script (no procedural generator), render3 saved: render3.
