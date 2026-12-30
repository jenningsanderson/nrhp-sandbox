---
nrhp_ref: '91000168'
nrhp_refs_all:
- '91000168'
name: Star Ranger Station Building, Old
state: oregon
county: Jackson
county_slug: jackson
city: Jacksonville
address: 6941 Upper Applegate Rd.
gers_id: 0cec70ea-cc1f-45b0-8b50-4fc5c8407fe5
status: held
publishable: false
held_reason: Footprint 0cec70ea 522m2 cross merges ranger office+residence/other station buildings; office
  lobe not delineated in latest Overture 2026-12-16.0, sculpted complex held footprint-fit 2/5 pending
  split/rematch.
lon: -123.05911244942517
lat: 42.1499681990969
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000168
quality:
  verdict: held
  held_reason: Footprint 0cec70ea 522m2 cross merges ranger office+residence/other station buildings;
    office lobe not delineated in latest Overture 2026-12-16.0, sculpted complex held footprint-fit 2/5
    pending split/rematch.
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint 0cec70ea 522m2 cross merges ranger office+residence/other station buildings;
    office lobe not delineated in latest Overture 2026-12-16.0, sculpted complex held footprint-fit 2/5
    pending split/rematch.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/91000168.py
model_file: models/oregon/jackson/models-by-gers/0cec70ea-cc1f-45b0-8b50-4fc5c8407fe5.gltf
index: models/oregon/jackson/index.yaml
---

# 91000168 — Star Ranger Station Building, Old

6941 Upper Applegate Rd., Jacksonville, Jackson County, Oregon.

Status **held** — held: Footprint 0cec70ea 522m2 cross merges ranger office+residence/other station buildings; office lobe not delineated in latest Overture 2026-12-16.0, sculpted complex held footprint-fit 2/5 pending split/rematch.. GERS `0cec70ea-cc1f-45b0-8b50-4fc5c8407fe5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000168.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 0cec70ea 522m2 cross merges ranger office+residence/other station buildings; office lobe not delineated in latest Overture 2026-12-16.0, sculpted complex held footprint-fit 2/5 pending split/rematch.

## Gaps

- HELD footprint-fit 2/5: office vs residence/garage lobes unestablished

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000168 — Star Ranger Station, Ruch**

Verdict: held
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st wood-frame ranger office,shiplap,medium wood-shingle gable,projecting centre gable porch timber posts,6/1 sash; residence/garage in station complex,photo office
Model: eave 3.6 m, total 6.6 m; GERS 0cec70ea-cc1f-45b0-8b50-4fc5c8407fe5; Overture footprint area 522 m2, queue height 4.70652961730957, floors None, match score 58.6. Bespoke script pipeline/manual/91000168.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint 27x37m cross merges office+residence/other station buildings; one gabled volume misrepresents separate buildings
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000168.py; models/oregon/by-gers/0cec70ea-cc1f-45b0-8b50-4fc5c8407fe5/model.gltf; models/oregon/by-gers/0cec70ea-cc1f-45b0-8b50-4fc5c8407fe5/metadata.json; render1; render2; 91000168-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (office+residence/other buildings merged in cross footprint); projecting centre gable porch enlarged per office photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 27x37m cross merges office+residence/other station buildings; one gabled volume misrepresents separate buildings
