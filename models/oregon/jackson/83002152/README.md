---
nrhp_ref: '83002152'
nrhp_refs_all:
- '83002152'
name: Fluhrer Bakery Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 29 N. Holly St.
gers_id: b1f75ab5-d324-4635-b733-d1e6be6de796
status: finished
publishable: true
held_reason: null
lon: -122.8766736125
lat: 42.3249246875
eave_height_m: 6.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002152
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
source_script: pipeline/manual/83002152.py
model_file: models/oregon/jackson/models-by-gers/b1f75ab5-d324-4635-b733-d1e6be6de796.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.8766736125
  lat: 42.3249246875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000010000000f08403c61fb85ec0e09b4b169c2945406c41ef8d21b85ec0907ccad69f294540189c1c9922b85ec0f64773bf9e2945404f7633a31fb85ec0ff644282982945400f03a7881db85ec061db47139429454053d9661918b85ec0d8929f9e882945403123618415b85ec0e839d8518b294540f5d901d715b85ec041237dff8b294540b900344a17b85ec01c9d4e0d8f29454090453fbf14b85ec09e899fb591294540351ce09318b85ec0288293c899294540eee2474618b85ec08d19f2199a29454087cc4bb41ab85ec043cb15399f2945408cdf6f0f1db85ec00f0643c29c294540d9a72dbf1db85ec0740d33349e294540f08403c61fb85ec0e09b4b169c294540
  bbox:
  - -122.8771117
  - 42.3244818
  - -122.8762663
  - 42.3251904
  index_anchor_offset_m: 4.39
---

# 83002152 — Fluhrer Bakery Building

29 N. Holly St., Medford, Jackson County, Oregon.

Status **finished**. GERS `b1f75ab5-d324-4635-b733-d1e6be6de796`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002152.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002152 Fluhrer Bakery Building, Medford — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/83002152-Text.pdf`, `83002152-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Fluhrer Bakery Art Deco 1-2st RC white stucco main 178x110ft + boiler L NW + SE extension, NE Holly facade fluted pilasters finials chevron parapet vertical scoring, plate-glass bays, 1933+1941 sections setback; photos to verify

Model: bespoke script `pipeline/manual/83002152.py`, rooted in Overture footprint
b1f75ab5-d324-4635-b733-d1e6be6de796 (2222 m2, Overture height 4.255404949188232 m, None floors,
match score 55.0). Eave 6.4 m, total 7.2 m, roof
flat, front azimuth 55 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/b1f75ab5-d324-4635-b733-d1e6be6de796/` (model.gltf, 301378 bytes,
sha256 c34ee24d04ae35f9..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/83002152.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/83002152-Text.pdf`), nomination photos viewed (`83002152-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 top-down roof, NE facade pilasters/finials/chevron parapet illegible; render3 NE front, added pilasters, finial crests and plate-glass bays; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
