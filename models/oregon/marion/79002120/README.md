---
nrhp_ref: '79002120'
nrhp_refs_all:
- '79002120'
name: Jarman, Daniel B., House and Garden
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 567 High St., SE
gers_id: db4dcf7d-279e-450e-95ec-0bbf98a630c7
status: finished
publishable: true
held_reason: null
lon: -123.03993824545455
lat: 44.935045890909095
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002120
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
source_script: pipeline/manual/79002120.py
model_file: models/oregon/marion/models-by-gers/db4dcf7d-279e-450e-95ec-0bbf98a630c7.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03993824545455
  lat: 44.935045890909095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000047b53e9b8bc25ec05ea10f96b1774640aa9619db90c25ec0aad6c22cb477464074c5d67d91c25ec0f360e696b1774640272ec72b90c25ec0d533cef0b07746400940924891c25ec084752d6bac774640ff44c07c8dc25ec08b24308caa774640230736f88cc25ec0605793a7ac774640873c388e8ec25ec054331070ad7746400bc2cbc28dc25ec0ff5657aab07746409b3dd00a8cc25ec0ff42ead1af77464047b53e9b8bc25ec05ea10f96b1774640
  bbox:
  - -123.0401301
  - 44.9348922
  - -123.0397709
  - 44.935186
  index_anchor_offset_m: 6.41
---

# 79002120 — Jarman, Daniel B., House and Garden

567 High St., SE, Salem, Marion County, Oregon.

Status **finished**. GERS `db4dcf7d-279e-450e-95ec-0bbf98a630c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002120.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Jarman, Daniel B., House and Garden (79002120) — Salem**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Spanish Colonial white stucco mission-tile gable/hip, E entrance forecourt 1st wings parabolic arch, circular stair tower double-tier conical roof, 4 stucco chimneys red caps, W balconies, photo S/driveway
- Model: 2 modelled floors, eave 6.2 m, total 10.0 m, hip roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `db4dcf7d-279e-450e-95ec-0bbf98a630c7`, footprint area 467 m², queue height None m / floors None, match score 79.4 (medium), NRHP point distance 1.6 m
- Bespoke features: tower_corner(b,FRONT,-1,3.0,10.5,3.0,mat='wall',octagon=True); balconies_front(b,FRONT,2,EAVE,2); chimneys(b,3,TOTAL); porch_front(b,FRONT,0.34,1.8,3.2,2)
- Render1 → render2: Render1 circular stair tower hidden on far corner; tower moved to visible corner and raised.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/79002120.py`, render1, render2, `models/oregon/by-gers/db4dcf7d-279e-450e-95ec-0bbf98a630c7/model.gltf`, `models/oregon/by-gers/db4dcf7d-279e-450e-95ec-0bbf98a630c7/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: circular stair tower enlarged with double-tier conical roof, arched E entry added, W balconies removed from E front per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
