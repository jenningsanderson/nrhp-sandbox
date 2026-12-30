---
nrhp_ref: '89000053'
nrhp_refs_all:
- '89000053'
name: Barker, S. B., Building
state: oregon
county: Gilliam
county_slug: gilliam
city: Condon
address: 333 S. Main St.
gers_id: f532c626-b2fe-4d39-a9fb-ac9f59748727
status: finished
publishable: true
held_reason: null
lon: -120.18513648333334
lat: 45.23432758333333
eave_height_m: 8.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000053
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000053.py
model_file: models/oregon/gilliam/models-by-gers/f532c626-b2fe-4d39-a9fb-ac9f59748727.gltf
index: models/oregon/gilliam/index.yaml
anchor:
  lon: -120.18513648333334
  lat: 45.23432758333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000ab645b61d50b5ec01463f437fc9d46403a1f436cd50b5ec0dc99aecc009e46403c516dcbdb0b5ec0d061bebc009e46404d2954dcdd0b5ec0f4ad6aa4009e4640be6e6cd1dd0b5ec02c77b00ffc9d4640ab645b61d50b5ec01463f437fc9d4640
  bbox:
  - -120.1854163
  - 45.2342548
  - -120.1848987
  - 45.2343994
  index_anchor_offset_m: 1.65
---

# 89000053 — Barker, S. B., Building

333 S. Main St., Condon, Gilliam County, Oregon.

Status **finished**. GERS `f532c626-b2fe-4d39-a9fb-ac9f59748727`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000053.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Barker, S. B., Building (89000053) — Condon**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Italianate painted brick E Main front 50x90ft +1st warehouse additions W (overall 50x133), 4 storefront bays central recessed entry, segmental-arch upper windows corbeled band/cornice parapet, awning, photo S elevation additions
- Model: 2 modelled floors, eave 8.2 m, total 8.9 m, flat roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `f532c626-b2fe-4d39-a9fb-ac9f59748727`, footprint area 633 m², queue height 5.505878448486328 m / floors None, match score 79.3 (medium), NRHP point distance 2.0 m
- Bespoke features: storefront; arch; awning_front(b,FRONT,3.7,0.92,1.5); crests(b,FRONT,EAVE,4)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/89000053.py`, render1, render2, `models/oregon/by-gers/f532c626-b2fe-4d39-a9fb-ac9f59748727/model.gltf`, `models/oregon/by-gers/f532c626-b2fe-4d39-a9fb-ac9f59748727/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: paired segmental-arch upper windows enlarged, corbelled cornice band per Sec7 (building photos later in PDF). Regenerated bespoke script (no procedural generator), render3 saved: render3.
