---
nrhp_ref: '89001860'
nrhp_refs_all:
- '89001860'
name: Hartley, Orrin B., House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 1029 State St.
gers_id: f3ec13f4-5af8-4536-b140-19ebccafe9a9
status: finished
publishable: true
held_reason: null
lon: -121.5229776153846
lat: 45.707675461538464
eave_height_m: 6.8
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001860.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001860.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001860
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
source_script: pipeline/manual/89001860.py
model_file: models/oregon/hood_river/models-by-gers/f3ec13f4-5af8-4536-b140-19ebccafe9a9.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.5229776153846
  lat: 45.707675461538464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000626534f279615ec042d0d1aa96da4640aa2b9fe579615ec0cc07043a93da4640e6779acc78615ec09d83674293da4640feb968c878615ec0265305a392da4640f23ff9bb77615ec0f6ce68ab92da4640f23ff9bb77615ec0cc07043a93da4640707b82c476615ec0cc07043a93da464028b517d176615ec042d0d1aa96da4640ab798ec877615ec071546ea296da46409337c0cc77615ec0ca6b257497da464098da520779615ec0faefc16b97da4640b01c210379615ec042d0d1aa96da4640626534f279615ec042d0d1aa96da4640
  bbox:
  - -121.523068
  - 45.7076
  - -121.522874
  - 45.707747
  index_anchor_offset_m: 0.75
---

# 89001860 — Hartley, Orrin B., House

1029 State St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `f3ec13f4-5af8-4536-b140-19ebccafe9a9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001860.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Hartley, Orrin B., House (89001860) — Hood River**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2.5st Colonial Revival 47.5x31.5ft hip front hip dormer, central 1st porch Tuscan posts balustrade, symmetrical front bays, modillion cornice, leaded glass, photo N front hillside
- Model: 2 modelled floors, eave 6.8 m, total 10.9 m, hip roof, principal-facade azimuth 0°
- Root: Overture footprint/GERS `f3ec13f4-5af8-4536-b140-19ebccafe9a9`, footprint area 198 m², queue height 5.088776111602783 m / floors None, match score 79.3 (medium), NRHP point distance 2.0 m
- Bespoke features: porch_front(b,FRONT,0.42,2.0,3.2,4); bay_front(b,FRONT,2,EAVE,0.18,2.4); bay_front(b,FRONT,2,EAVE,0.82,2.4); dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/89001860.py`, render1, render2, `models/oregon/by-gers/f3ec13f4-5af8-4536-b140-19ebccafe9a9/model.gltf`, `models/oregon/by-gers/f3ec13f4-5af8-4536-b140-19ebccafe9a9/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: central Tuscan porch enlarged with balustrade, symmetrical front bays enlarged per Sec7/N photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
