---
nrhp_ref: '79003737'
nrhp_refs_all:
- '79003737'
name: Neighborhood House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3030 SW 2nd Ave.
gers_id: ccaa5cb0-b74e-49c5-b612-15c3da0ac984
status: held
publishable: false
held_reason: HELD footprint 1434m2/29x59m merges 1st L-shaped additions (S7) extruded full 2st+raised-basement
  height; form wrong as sited
lon: -122.6794573
lat: 45.5011322
eave_height_m: 10.5
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003737
quality:
  verdict: held
  held_reason: HELD footprint 1434m2/29x59m merges 1st L-shaped additions (S7) extruded full 2st+raised-basement
    height; form wrong as sited
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: HELD footprint 1434m2/29x59m merges 1st L-shaped additions (S7) extruded full 2st+raised-basement
    height; form wrong as sited
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/79003737.py
model_file: models/oregon/multnomah/models-by-gers/ccaa5cb0-b74e-49c5-b612-15c3da0ac984.gltf
index: models/oregon/multnomah/index.yaml
---

# 79003737 — Neighborhood House

3030 SW 2nd Ave., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 1434m2/29x59m merges 1st L-shaped additions (S7) extruded full 2st+raised-basement height; form wrong as sited. GERS `ccaa5cb0-b74e-49c5-b612-15c3da0ac984`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003737.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 1434m2/29x59m merges 1st L-shaped additions (S7) extruded full 2st+raised-basement height; form wrong as sited

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79003737 — Neighborhood House, Portland**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: Georgian Revival brick 2st+raised basement, symmetrical W facade central terra-cotta pedimented portico, cream terra-cotta cornice, Palladian S window, 7-bay E; photo W/S corner (additions in footprint)
Model: eave 10.5m total 11.2m, rooted in Overture footprint/GERS ccaa5cb0-b74e-49c5-b612-15c3da0ac984 (1434m2), bespoke script pipeline/manual/79003737.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/79003737.py; models/oregon/by-gers/ccaa5cb0-b74e-49c5-b612-15c3da0ac984/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/79003737.py`: DEMOTE held: footprint 1434m2/29x59m merges 1st L additions (S7) extruded full 2st+basement; portico/Palladian added but form wrong as sited.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **held** — HELD footprint 1434m2/29x59m merges 1st L-shaped additions (S7) extruded full 2st+raised-basement height; form wrong as sited (demoted by independent reviewer).
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
