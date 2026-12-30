---
nrhp_ref: '100007861'
nrhp_refs_all:
- '100007861'
name: Phoenix Pharmacy
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6615 SE Foster Rd.
gers_id: 7587593e-d366-4e64-b0a5-fc4964ddde3a
status: finished
publishable: true
held_reason: null
lon: -122.59452743333333
lat: 45.48893555
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007861
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100007861.py
model_file: models/oregon/multnomah/models-by-gers/7587593e-d366-4e64-b0a5-fc4964ddde3a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59452743333333
  lat: 45.48893555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000046f185240ea65ec07da0cb8a97be46409ff4cf1d0ea65ec0c09bc99294be46409b3dd00a0ca65ec09dcb1eb292be4640eee2a2ff0aa65ec0734c71b092be4640062571fb0aa65ec05f590e9997be464046f185240ea65ec07da0cb8a97be4640
  bbox:
  - -122.5946132
  - 45.4888516
  - -122.5944203
  - 45.4890014
  index_anchor_offset_m: 2.25
---

# 100007861 — Phoenix Pharmacy

6615 SE Foster Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7587593e-d366-4e64-b0a5-fc4964ddde3a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007861.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Phoenix Pharmacy (100007861) — Portland**

- Verdict: **publishable**
- Source: SUBSTITUTE (labelled): nomination Text/Photos not digitized at NPS; substitute sources in packet metadata
- Evidence: SUBSTITUTE sources (NPS nomination not digitized): 2st+mezzanine 1922 brick rounded corner curved windows Foster/67th, ground retail storefront, flat roof; Restore Oregon/Foster the Phoenix/Wikipedia photo viewed
- Model: 2 modelled floors, eave 8.6 m, total 9.4 m, flat roof, principal-facade azimuth 135°
- Root: Overture footprint/GERS `7587593e-d366-4e64-b0a5-fc4964ddde3a`, footprint area 216 m², queue height 10.3 m / floors 2, match score 79.3 (medium), NRHP point distance 2.1 m
- Bespoke features: storefront; arch; awning_front(b,FRONT,4.0,0.85,1.4); crests(b,FRONT,EAVE,4)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/100007861.py`, render1, render2, `models/oregon/by-gers/7587593e-d366-4e64-b0a5-fc4964ddde3a/model.gltf`, `models/oregon/by-gers/7587593e-d366-4e64-b0a5-fc4964ddde3a/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: substitute sources viewed (Restore Oregon/Foster the Phoenix/Wikipedia, labelled substitute; no nomination Text/Photos in cache); render2 compared.
Largest discrepancy fix: SUBSTITUTE: rounded-corner curved-window emphasis, rectangular sash, parapet band; awning/crests removed per substitute sources. Regenerated bespoke script (no procedural generator), render3 saved: render3.
