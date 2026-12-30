---
nrhp_ref: '93000015'
nrhp_refs_all:
- '93000015'
name: Francis, Clarence E., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Milwaukie
address: 9717 SE. Cambridge Ln.
gers_id: 7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c
status: finished
publishable: true
held_reason: null
lon: -122.65034311219512
lat: 45.451987090243904
eave_height_m: 4.7
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000015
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
source_script: pipeline/manual/93000015.py
model_file: models/oregon/clackamas/models-by-gers/7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.65034311219512
  lat: 45.451987090243904
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000029000000c23ae9d89ca95ec0e3f1fe89dbb94640c7accdb59ea95ec0d78bfc55dbb94640d2e4bdc59ea95ec02afae879dcb94640f6d445659ea95ec0b9b4d084dcb94640020d36759ea95ec0ca6141abddb94640f67585e39ea95ec0a6e7829fddb94640de4ac0f99ea95ec04cde0033dfb946401f4ebbf39fa95ec0b2eb2818dfb94640ba298afc9fa95ec0d51d30b4dfb94640f524fac6a1a95ec0f336db81dfb94640ad4786c1a1a95ec0c328081edfb9464065d707a3a3a95ec023032fe9deb946400ca6ab85a3a95ec00c0f50d0dcb94640245e4315a3a95ec0c548e5dcdcb946405f03c70aa3a95ec0cb67791edcb94640009f69d3a2a95ec0dda45824dcb9464018ca2ebda2a95ec0786f568edab9464084c8d8bfa1a95ec0a82105aadab9464084dfe1d1a1a95ec0783b0cf7dbb94640ba3df7d4a0a95ec0a7edba12dcb94640fbfe72d2a0a95ec001c3f2e7dbb94640cc1eb292a0a95ec0a7bfa8eedbb94640de167662a0a95ec0c1b1c288d8b94640011e0714a0a95ec0912d2691d8b946401949ccfd9fa95ec0c2b7fafbd6b94640de02098a9fa95ec07af18f08d7b94640ccae20729fa95ec06387e75bd5b9464032946ea69da95ec0456e3c8ed5b946400f31b9ac9da95ec069723106d6b9464033dc25169da95ec00a6af816d6b9464027d2472a9da95ec0f1f3df83d7b946402112746a9da95ec04af7297dd7b9464050ad19749da95ec07a612129d8b94640273108ac9ca95ec097d6f03ed8b94640da4ea5b09ca95ec079eb5795d8b94640c2f869dc9ba95ec02c20feabd8b94640395a7ad99ba95ec0627b7775d8b94640109ce9149aa95ec0afa2f5a6d8b94640466a90389aa95ec007e28629dbb946405cffaecf9ca95ec072c68be0dab94640c23ae9d89ca95ec0e3f1fe89dbb94640
  bbox:
  - -122.6506126
  - 45.4518237
  - -122.6500294
  - 45.4521394
  index_anchor_offset_m: 9.93
---

# 93000015 — Francis, Clarence E., House

9717 SE. Cambridge Ln., Milwaukie, Clackamas County, Oregon.

Status **finished**. GERS `7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000015.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Francis, Clarence E., House (93000015) — Milwaukie**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Tudor dark-red clinker brick, half-timbered stucco upper, many-gabled steep shake roof, leaded casements, U-plan, cast-stone doorway recessed porch, photos garden elevations; footprint 690m2 includes wings
- Model: 2 modelled floors, eave 6.4 m, total 12.3 m, gable roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c`, footprint area 690 m², queue height 5.879444599151611 m / floors None, match score 79.4 (medium), NRHP point distance 1.8 m
- Bespoke features: porch_front(b,FRONT,0.3,1.8,3.0,2); chimneys(b,2,TOTAL); dormers_front(b,FRONT,2,EAVE,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/93000015.py`, render1, render2, `models/oregon/by-gers/7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c/model.gltf`, `models/oregon/by-gers/7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: 1.5st Tudor massing lowered (EAVE 6.4->4.7, TOTAL 12.3->9.9) per Sec7/photo; many-gabled dormers added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
