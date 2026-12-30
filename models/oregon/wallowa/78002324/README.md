---
nrhp_ref: '78002324'
nrhp_refs_all:
- '78002324'
name: First Bank of Joseph
state: oregon
county: Wallowa
county_slug: wallowa
city: Joseph
address: 2nd and Main Sts.
gers_id: d2acad44-73e7-4603-96a5-8b5f63f2280a
status: held
publishable: false
held_reason: Footprint 498m2 stepped 24x27.5m vs nomination 25x91ft (211m2); merges adjacent masses, needs
  rematch
lon: -117.2295025
lat: 45.350813
eave_height_m: 7.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002324
quality:
  verdict: held
  held_reason: Footprint 498m2 stepped 24x27.5m vs nomination 25x91ft (211m2); merges adjacent masses,
    needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 498m2 stepped 24x27.5m vs nomination
    25x91ft (211m2); merges adjacent masses, needs rematch | Verdict: held — Footprint 498m2 stepped 24x27.5m
    vs nomination 25x91ft (211m2); merges adjacent masses, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/78002324.py
model_file: models/oregon/wallowa/models-by-gers/d2acad44-73e7-4603-96a5-8b5f63f2280a.gltf
index: models/oregon/wallowa/index.yaml
---

# 78002324 — First Bank of Joseph

2nd and Main Sts., Joseph, Wallowa County, Oregon.

Status **held** — held: Footprint 498m2 stepped 24x27.5m vs nomination 25x91ft (211m2); merges adjacent masses, needs rematch. GERS `d2acad44-73e7-4603-96a5-8b5f63f2280a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002324.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 498m2 stepped 24x27.5m vs nomination 25x91ft (211m2); merges adjacent masses, needs rematch | Verdict: held — Footprint 498m2 stepped 24x27.5m vs nomination 25x91ft (211m2); merges adjacent masses, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002324 First Bank of Joseph, Joseph — manual model review (tranche 23)**

Verdict: **held** — Footprint 498m2 stepped 24x27.5m vs nomination 25x91ft (211m2); merges adjacent masses, needs rematch

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/78002324-Text.pdf`, `78002324-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1887 First Bank of Joseph 2st High Victorian Italianate 25x91ft, stilted flat arches 1st, rectangular arches moldings 2nd, metal bracket cornice, belt course, truncated S/W corner entrance cast-iron crocketed columns portico; photos to verify material/corner

Model: bespoke script `pipeline/manual/78002324.py`, rooted in Overture footprint
d2acad44-73e7-4603-96a5-8b5f63f2280a (498 m2, Overture height None m, None floors,
match score 55.0). Eave 7.0 m, total 7.8 m, roof
flat, front azimuth 225 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/d2acad44-73e7-4603-96a5-8b5f63f2280a/` (model.gltf, 320819 bytes,
sha256 797c649e93a9cb21..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/78002324.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 498m2 stepped 24x27.5m vs nomination 25x91ft (211m2); merges adjacent masses, needs rematch
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002324-Text.pdf`), nomination photos viewed (`78002324-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: truncated corner entrance portico with cast-iron columns missing; added corner columns/portico slab, bracket cornice and belt course; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
