---
nrhp_ref: '06000662'
nrhp_refs_all:
- '06000662'
name: Marx--Schaefers House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1718 Lincoln St.
gers_id: 3227ba9f-3b87-40a1-a92e-6604ac83ecc6
status: finished
publishable: true
held_reason: null
lon: -123.09739960666666
lat: 44.04093027333333
eave_height_m: 3.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000662
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged-garage
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: Held after independent review. Demoted
    by reviewer.'
sculpt: sculpt.py
source_script: pipeline/manual/06000662.py
model_file: models/oregon/lane/models-by-gers/3227ba9f-3b87-40a1-a92e-6604ac83ecc6.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09739960666666
  lat: 44.04093027333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000f0000008dcf64ff3cc65ec052f932ac3d054640693b01a83dc65ec01038b7ae3d0546405d1a1aaa3dc65ec08ee9094b3c05464081c586133dc65ec0646a5c493c05464040040b163dc65ec0717a72a83a054640b3582f2b39c65ec0e2bf8a9d3a0546402aba3f2839c65ec0702c83c53c0546400654eef439c65ec02e6b07c83c054640dcd440f339c65ec0b18ba2073e05464023f433f53ac65ec06fca260a3e0546408e345df43ac65ec05d4590943e054640581b63273cc65ec0b043eb973e054640237bce273cc65ec06ff8382e3e054640f90f8efe3cc65ec02e37bd303e0546408dcf64ff3cc65ec052f932ac3d054640
  bbox:
  - -123.0975137
  - 44.0408513
  - -123.0972386
  - 44.0409727
  index_anchor_offset_m: 3.34
---

# 06000662 — Marx--Schaefers House

1718 Lincoln St., Eugene, Lane County, Oregon.

Status **finished**. GERS `3227ba9f-3b87-40a1-a92e-6604ac83ecc6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000662.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged-garage

## Gaps

- East strip not modelled; shared polygon split needed

## Judge / review summary

Review verdicts: Verdict: Publishable | Verdict: Held after independent review. Demoted by reviewer.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06000662 — Marx--Schaefers House, Eugene**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Craftsman square plan weatherboard, side-facing gable composition roof wide bargeboards eave brackets, large east gable dormer 6 casements, east entry porch south half grouped square posts gable roof solid railing, north porch similar, 6/1 sash, brick chimneys east/north; colour photos east/north/west, dormer/porch detail
Model: eave 3.9 m, total 7.0 m, floors 1, roof gable-side, front azimuth 90, GERS 3227ba9f-3b87-40a1-a92e-6604ac83ecc6, footprint area 230 m2, queue height 5.392296314239502, queue floors None, score 77.6. Bespoke features: dormers_front(b,FRONT,1,EAVE,TOTAL); porch_front(b,FRONT,0.55,2.5,3.2,4); pediment_front(b,FRONT,3.2,4.4,width_frac=0.42,depth=2.3)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs colour photo: east porch/dormer too small at left face; widened porch, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/06000662.py; models/oregon/by-gers/3227ba9f-3b87-40a1-a92e-6604ac83ecc6/model.gltf + metadata.json; render1, render2, 06000662-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review. Demoted by reviewer.

Re-read Section 7 from `conflation/oregon/cache/06000662-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/06000662-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: DEMOTED to held: Section 7 is a basically square-plan 1.5-storey house with a detached non-contributing garage, but the footprint is 230m2 in a 22.0x13.4m elongated polygon merging an eastern mass (garage/adjacent) with the house; render2 is a long low bar unlike the square Craftsman photo. Needs rematch/split.

Regenerated from bespoke `pipeline/manual/06000662.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
