---
nrhp_ref: '91000809'
nrhp_refs_all:
- '91000809'
name: Humason, Orlando, House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 908 Court St.
gers_id: 3c826b55-ab9b-4f72-8aca-5fa0b261ae8e
status: finished
publishable: true
held_reason: null
lon: -121.18707739999999
lat: 45.59744884
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000809.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000809.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000809
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **publishable | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/91000809.py
model_file: models/oregon/wasco/models-by-gers/3c826b55-ab9b-4f72-8aca-5fa0b261ae8e.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18707739999999
  lat: 45.59744884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000008c0f58defa4b5ec045c252b879cc4640cf3b0444f74b5ec0d55a988576cc4640ffab3363f64b5ec03f1fc07d78cc4640bc7f87fdf94b5ec097169a907bcc46408c0f58defa4b5ec045c252b879cc4640
  bbox:
  - -121.1871868
  - 45.597367
  - -121.1869133
  - 45.5975209
  index_anchor_offset_m: 2.09
---

# 91000809 — Humason, Orlando, House

908 Court St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `3c826b55-ab9b-4f72-8aca-5fa0b261ae8e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000809.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000809 Humason, Orlando, House, The Dalles — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/91000809-Text.pdf`, `91000809-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Humason 1860 1.5st Gothic Revival cottage steep gable intersecting front gables, full-width front porch + upper veranda spindle railing 6 columns, pointed-arch entry+gable portal, cedar siding (orig board&batten), 2 ridge brick chimneys, rear lean-to, front W; photos to verify

Model: bespoke script `pipeline/manual/91000809.py`, rooted in Overture footprint
3c826b55-ab9b-4f72-8aca-5fa0b261ae8e (155 m2, Overture height 6.568168640136719 m, None floors,
match score 55.0). Eave 4.6 m, total 7.8 m, roof
gable, front azimuth 240 deg. Features coded explicitly in the
script from the evidence above (porch/columns/bays/dormers/chimneys/bands/
parapet/crest/awning/balconies as documented). No generic generator, no photo
textures; inference labelled in gaps.

Iterations: render1 (render1) compared with nomination photos.
Largest discrepancy: front-edge selection chose the longest edge within 60 deg
of the front azimuth, putting porch/bay/crest features on a side elevation for
short-front houses, and a few height/azimuth calls (Holmes piazza front,
Honeyman warehouse height, Jantzen sawtooth tone, Imperial Garage azimuth).
Fix applied before render2: front edge = closest-azimuth edge (tie: longest),
plus those per-building corrections. Render2 (render2) re-checked
against photos; remaining differences are footprint mismatch (if held above),
fine ornament simplification, and unseen-elevation inference.

Gaps: Unseen elevations inferred from footprint bay rhythm; undocumented inference; Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

Files: packet `models/oregon/by-gers/3c826b55-ab9b-4f72-8aca-5fa0b261ae8e/` (model.gltf, 214146 bytes,
sha256 c38f8de4ef0e122c..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/91000809.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91000809-Text.pdf`), nomination photos viewed (`91000809-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: upper veranda rail/posts and pointed-arch gable portal missing, porch slabs floating; added veranda rail/posts, front gable pediment and porch columns; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
