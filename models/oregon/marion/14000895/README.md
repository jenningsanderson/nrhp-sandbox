---
nrhp_ref: '14000895'
nrhp_refs_all:
- '14000895'
name: Gaiety Hollow
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 545 Mission St., NE.
gers_id: 51d7838b-ddd6-43ea-b474-501c7f9d9fbf
status: finished
publishable: true
held_reason: null
lon: -123.03990828571429
lat: 44.932680885714284
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000895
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
source_script: pipeline/manual/14000895.py
model_file: models/oregon/marion/models-by-gers/51d7838b-ddd6-43ea-b474-501c7f9d9fbf.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03990828571429
  lat: 44.932680885714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000008ddfcac88fc25ec0c24d469561774640be6fd7a68cc25ec0101fd8f15f77464077f123238cc25ec00fa3d6ea617746407cf376df8cc25ec01532fc4c62774640594ba6af8cc25ec0d356db0363774640ec18b2158fc25ec0ea364d44647746408ddfcac88fc25ec0c24d469561774640
  bbox:
  - -123.0400259
  - 44.9326155
  - -123.0398033
  - 44.9327474
  index_anchor_offset_m: 1.05
---

# 14000895 — Gaiety Hollow

545 Mission St., NE., Salem, Marion County, Oregon.

Status **finished**. GERS `51d7838b-ddd6-43ea-b474-501c7f9d9fbf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000895.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000895 Gaiety Hollow, Salem — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/14000895-Text.pdf`, `14000895-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Colonial Revival L-plan steep side-gable no eaves, attached garage E lower ridge, 2 gabled wall dormers front S +1 garage, painted brick W+lower S, shingle elsewhere, entry E side front shed canopy carved brackets, 5-ganged casement focal window, flush chimney W; Photos stub, embedded in Text

Model: bespoke script `pipeline/manual/14000895.py`, rooted in Overture footprint
51d7838b-ddd6-43ea-b474-501c7f9d9fbf (146 m2, Overture height None m, None floors,
match score 55.0). Eave 5.6 m, total 8.8 m, roof
gable, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/51d7838b-ddd6-43ea-b474-501c7f9d9fbf/` (model.gltf, 103863 bytes,
sha256 9bce0657da686f01..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/14000895.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/14000895-Text.pdf`), nomination photos viewed (`14000895-Photos.pdf`, embedded Text photos), render2 compared with photo/text.
Largest discrepancy fix: gabled wall dormers tiny, painted-brick lower front and attached garage missing; enlarged dormers, brick lower band and garage block with dormer; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
