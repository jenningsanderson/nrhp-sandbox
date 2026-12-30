---
nrhp_ref: 08000544
nrhp_refs_all:
- 08000544
name: Camp Arboretum Sign Shop
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 8592-8399 NW Peavy Arboretum
gers_id: c925e3c6-876b-4ead-9e5e-fa7cd06da3eb
status: finished
publishable: true
held_reason: null
lon: -123.23283052
lat: 44.65596798
eave_height_m: 5.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000544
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
source_script: pipeline/manual/08000544.py
model_file: models/oregon/benton/models-by-gers/c925e3c6-876b-4ead-9e5e-fa7cd06da3eb.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.23283052
  lat: 44.65596798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006c825e6ee6ce5ec086c8e9ebf953464054c48e6be8ce5ec0f827a72cf9534640134e6617e7ce5ec0a2fabd03f25346402c0c361ae5ce5ec0309b00c3f25346406c825e6ee6ce5ec086c8e9ebf9534640
  bbox:
  - -123.2329358
  - 44.6558232
  - -123.2327333
  - 44.6560645
  index_anchor_offset_m: 2.69
---

# 08000544 — Camp Arboretum Sign Shop

8592-8399 NW Peavy Arboretum, Corvallis, Benton County, Oregon.

Status **finished**. GERS `c925e3c6-876b-4ead-9e5e-fa7cd06da3eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000544.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000544 Camp Arboretum Sign Shop, Corvallis — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/08000544-Text.pdf`, `08000544-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1936 CCC rustic sign shop 2st wood 80x29.25ft 27ft to apex, gable cedar-shake roof, log-post framing, gray paint blue window framing, plain brick chimney center, N front w/ two 10.5ft sliding doors, 6-light single-hung windows; Photos PDF not digitized stub, photos embedded in Text nomination

Model: bespoke script `pipeline/manual/08000544.py`, rooted in Overture footprint
c925e3c6-876b-4ead-9e5e-fa7cd06da3eb (250 m2, Overture height 4.12468147277832 m, None floors,
match score 55.0). Eave 5.4 m, total 8.2 m, roof
gable, front azimuth 345 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/c925e3c6-876b-4ead-9e5e-fa7cd06da3eb/` (model.gltf, 108179 bytes,
sha256 c1ec7915a7c9bae3..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/08000544.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/08000544-Text.pdf`), nomination photos viewed (`08000544-Photos.pdf`, embedded Text photos), render2 compared with photo/text.
Largest discrepancy fix: sliding doors were on gable end; Sec7/embedded drawings put two 10.5ft sliding doors on north long facade - moved doors there with blue-trim windows and center brick chimney; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side); front azimuth corrected 345->75 (NE long facade). Regenerated bespoke script (no procedural generator), render3 saved: render3.
