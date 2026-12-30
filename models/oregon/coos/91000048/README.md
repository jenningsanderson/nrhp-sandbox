---
nrhp_ref: '91000048'
nrhp_refs_all:
- '91000048'
name: Coke, J. S., Building
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 150 Central Ave.
gers_id: 7f802703-badf-49f2-ba98-a64c085efbee
status: finished
publishable: true
held_reason: null
lon: -124.21372195
lat: 43.36830931666666
eave_height_m: 5.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000048.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000048.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000048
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
source_script: pipeline/manual/91000048.py
model_file: models/oregon/coos/models-by-gers/7f802703-badf-49f2-ba98-a64c085efbee.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21372195
  lat: 43.36830931666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000a2a87d84ab0d5fc0389f3a5629af45408d81d0d5b10d5fc01b2a6b4029af45408d81d0d5b10d5fc00d6d003620af4540aec96482ab0d5fc00d6d003620af4540e469f981ab0d5fc00d6d003620af4540a2a87d84ab0d5fc0389f3a5629af4540
  bbox:
  - -124.2139792
  - 43.3681705
  - -124.213593
  - 43.368449
  index_anchor_offset_m: 5.2
---

# 91000048 — Coke, J. S., Building

150 Central Ave., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `7f802703-badf-49f2-ba98-a64c085efbee`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000048.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000048 Coke, J. S., Building, Coos Bay — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/91000048-Text.pdf`, `91000048-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1910 Coke Bldg orig 3st 50x100ft yellow California brick S/W, cornice+parapet, belt course, Chicago windows SW, pedimented Ionic portico removed (outline), 1.5st additions N wrapping lots 3/6/7; photos brick window detail, S elevation belt/storefront

Model: bespoke script `pipeline/manual/91000048.py`, rooted in Overture footprint
7f802703-badf-49f2-ba98-a64c085efbee (963 m2, Overture height None m, 2 floors,
match score 55.0). Eave 5.0 m, total 11.2 m, roof
none, front azimuth 180 deg. Features coded explicitly in the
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

Gaps: Stepped inset approximates 3st original + 1.5st additions within square merged footprint; exact lot-line split undocumented in footprint; Portico removed historically, not modelled as extant; Unseen elevations inferred

Files: packet `models/oregon/by-gers/7f802703-badf-49f2-ba98-a64c085efbee/` (model.gltf, 129338 bytes,
sha256 96647bece8fbd84d..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/91000048.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91000048-Text.pdf`), nomination photos viewed (`91000048-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: upper block set back 4.5m as podium misstated flush 3-story street facade with 1.5-story additions; added flush cornice/parapet, belt course and Chicago-window panels on front; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
