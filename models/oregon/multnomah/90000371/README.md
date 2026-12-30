---
nrhp_ref: '90000371'
nrhp_refs_all:
- '90000371'
name: Blake McFall Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 215 SE. Ankeny St.
gers_id: aeca700d-c39a-4d7c-b1a1-af64de39082d
status: finished
publishable: true
held_reason: null
lon: -122.66325028571428
lat: 45.522492128571436
eave_height_m: 18.6
total_height_m: 19.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000371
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
source_script: pipeline/manual/90000371.py
model_file: models/oregon/multnomah/models-by-gers/aeca700d-c39a-4d7c-b1a1-af64de39082d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66325028571428
  lat: 45.522492128571436
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f8df4a766caa5ec038eb9d1be4c2464072a197f672aa5ec056606d31e4c246400491459a78aa5ec0b596b844e4c24640ecaa9be678aa5ec04016a243e0c2464087866aef78aa5ec0aede3c30dbc246403ab8cf856caa5ec09c734b06dbc24640f8df4a766caa5ec038eb9d1be4c24640
  bbox:
  - -122.6636313
  - 45.5223091
  - -122.66287
  - 45.5225912
  index_anchor_offset_m: 11.11
---

# 90000371 — Blake McFall Company Building

215 SE. Ankeny St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `aeca700d-c39a-4d7c-b1a1-af64de39082d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000371.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000371 Blake McFall Company Building, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/90000371-Text.pdf`, `90000371-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 5st red brick Commercial, concrete base, cast-stone trim, monumental pilasters 6 bays E/W + 12 bays S, soldier courses, 5th-floor stone capitals/course, brick parapet corner towers, NE sheet-metal water tower on steel, S loading dock; photos S/E elevations + water tower

Model: bespoke script `pipeline/manual/90000371.py`, rooted in Overture footprint
aeca700d-c39a-4d7c-b1a1-af64de39082d (1813 m2, Overture height 20.3 m, 5 floors,
match score 55.0). Eave 18.6 m, total 19.4 m, roof
flat, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/aeca700d-c39a-4d7c-b1a1-af64de39082d/` (model.gltf, 585167 bytes,
sha256 bcb6596f45371d29..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/90000371.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000371-Text.pdf`), nomination photos viewed (`90000371-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: NE sheet-metal water tower missing/small in render2; added tank on steel legs at roof corner plus monumental pilasters and corner parapet towers; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
