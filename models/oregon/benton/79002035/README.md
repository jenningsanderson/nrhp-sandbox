---
nrhp_ref: '79002035'
nrhp_refs_all:
- '79002035'
name: Benton County State Bank Building
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 155 SW Madison Ave.
gers_id: 49568af9-4e75-4264-98de-4d0b1cb0bc68
status: finished
publishable: true
held_reason: null
lon: -123.25991156
lat: 44.56316438
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002035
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
source_script: pipeline/manual/79002035.py
model_file: models/oregon/benton/models-by-gers/49568af9-4e75-4264-98de-4d0b1cb0bc68.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.25991156
  lat: 44.56316438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000558f8f71a0d05ec00e2840b9124846400e428a4b9fd05ec07728af3a1748464046a11b50a5d05ec0c91a9a571a484640c38eb575a6d05ec0cb5a54d515484640558f8f71a0d05ec00e2840b912484640
  bbox:
  - -123.2601599
  - 44.5630714
  - -123.2597226
  - 44.5633039
  index_anchor_offset_m: 3.49
---

# 79002035 — Benton County State Bank Building

155 SW Madison Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `49568af9-4e75-4264-98de-4d0b1cb0bc68`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002035.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002035 Benton County State Bank Building, Corvallis — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/79002035-Text.pdf`, `79002035-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 2st Richardsonian buff pressed brick 57x101ft, rock-cut stone trim, rounded projecting corner bay entrance w/ granite columns, round-arch ground openings, trabeated 2nd, corbelled arcade + shallow parapet, belt courses, 4-bay 2nd St / 7-bay Madison; photos SW corner round bay, arches, arcade

Model: bespoke script `pipeline/manual/79002035.py`, rooted in Overture footprint
49568af9-4e75-4264-98de-4d0b1cb0bc68 (504 m2, Overture height None m, 2 floors,
match score 55.0). Eave 8.2 m, total 9.0 m, roof
flat, front azimuth 200 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/49568af9-4e75-4264-98de-4d0b1cb0bc68/` (model.gltf, 283129 bytes,
sha256 f47299c314cc48d1..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/79002035.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002035-Text.pdf`), nomination photos viewed (`79002035-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: rounded corner entrance bay/granite columns hidden at far end; enlarged corner bay with columns and round-arch arcade panels on both street fronts; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
