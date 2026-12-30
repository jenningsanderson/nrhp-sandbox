---
nrhp_ref: '92000086'
nrhp_refs_all:
- '92000086'
name: Ricen, Dr. Leo, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2624 NW. Overton St.
gers_id: 97117bc5-e980-4182-9a9b-c215bd4ee2fe
status: finished
publishable: true
held_reason: null
lon: -122.70532190769231
lat: 45.531625815384615
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000086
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
source_script: pipeline/manual/92000086.py
model_file: models/oregon/multnomah/models-by-gers/97117bc5-e980-4182-9a9b-c215bd4ee2fe.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70532190769231
  lat: 45.531625815384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000005971056f23ad5ec0db824a010ec4464083f0b27023ad5ec010f230a30ec446405fb8736124ad5ec09374289e0ec446403539c65f24ad5ec0c9456bfb0dc44640344d333825ad5ec0e18739f70dc4464064d1cf2f25ad5ec03031f1a20ac44640c3c2ff0c25ad5ec0c5f0c7a30ac44640cfe3e60a25ad5ec03d2762b609c44640ee47e58123ad5ec078e3eebd09c446408307bc8223ad5ec048bb760e0ac4464030f5f3a622ad5ec03079a8120ac446402af004b122ad5ec02e81a5040ec446405971056f23ad5ec0db824a010ec44640
  bbox:
  - -122.7053967
  - 45.5315464
  - -122.70524
  - 45.5316967
  index_anchor_offset_m: 0.27
---

# 92000086 — Ricen, Dr. Leo, House

2624 NW. Overton St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `97117bc5-e980-4182-9a9b-c215bd4ee2fe`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000086.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Ricen, Dr. Leo, House (92000086) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 1.5st stucco bungalow hip, barrel-vault porch 4 Ionic columns, eyebrow eaves, large barrel dormer strip windows, side barrel dormers, shallow bays, curved chimney, photos front/side
- Model: 1 modelled floors, eave 3.8 m, total 7.6 m, hip roof, principal-facade azimuth 0°
- Root: Overture footprint/GERS `97117bc5-e980-4182-9a9b-c215bd4ee2fe`, footprint area 177 m², queue height 5.2 m / floors 1, match score 79.4 (medium), NRHP point distance 1.6 m
- Bespoke features: porch_front(b,FRONT,0.52,2.0,3.1,4); dormers_front(b,FRONT,1,EAVE,TOTAL); bay_front(b,FRONT,1,EAVE,0.82,2.6); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/92000086.py`, render1, render2, `models/oregon/by-gers/97117bc5-e980-4182-9a9b-c215bd4ee2fe/model.gltf`, `models/oregon/by-gers/97117bc5-e980-4182-9a9b-c215bd4ee2fe/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: barrel-vault porch arch + large barrel dormer + tall curved chimney added per Sec7/photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
