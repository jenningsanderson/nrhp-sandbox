---
nrhp_ref: '90001591'
nrhp_refs_all:
- '90001591'
name: Wheeldon Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 910 SW. Park Ave.
gers_id: 912368dd-9542-440d-9e4a-6b4305f14e51
status: finished
publishable: true
held_reason: null
lon: -122.6812507
lat: 45.5180311
eave_height_m: 15.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001591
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
source_script: pipeline/manual/90001591.py
model_file: models/oregon/multnomah/models-by-gers/912368dd-9542-440d-9e4a-6b4305f14e51.gltf
index: models/oregon/multnomah/index.yaml
---

# 90001591 — Wheeldon Apartment Building

910 SW. Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `912368dd-9542-440d-9e4a-6b4305f14e51`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001591.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Wheeldon Apartment Building (90001591) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 5st Tudor Revival base+3st red-brick shaft+top, crenelated parapet, cast-stone trim flat pointed arches, cement-plaster base, corner Park/Taylor, photo looking SE
- Model: 5 modelled floors, eave 15.5 m, total 16.5 m, flat roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `912368dd-9542-440d-9e4a-6b4305f14e51`, footprint area 477 m², queue height 16.5 m / floors 5, match score 79.5 (medium), NRHP point distance 1.5 m
- Bespoke features: crenellate(b,FRONT,EAVE,16); band(b,0,3.2,'stone',0.14); bay_front(b,FRONT,5,EAVE,0.5,3.4)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/90001591.py`, render1, render2, `models/oregon/by-gers/912368dd-9542-440d-9e4a-6b4305f14e51/model.gltf`, `models/oregon/by-gers/912368dd-9542-440d-9e4a-6b4305f14e51/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: differentiated top story band + crenelated parapet strengthened, centre bay reduced per Sec7/SE photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
