---
nrhp_ref: '75001580'
nrhp_refs_all:
- '75001580'
name: Rock Creek Methodist Church
state: oregon
county: Clackamas
county_slug: clackamas
city: Molalla
address: W of Molalla off OR 211
gers_id: 1585c43b-9728-472d-aad2-525eed043001
status: held
publishable: false
held_reason: Latest Overture 2026-12-16.0 ML footprint 1585c43b 8.4x11.8m/98.5m2 long axis N-S contradicts
  nomination 20x24ft church S long elevation + vestibule east (~60m2); identity plausible (Rock Creek
  Church place inside) but footprint-fit 1.5/5, held pending footprint redraw/rematch.
lon: -122.7142728
lat: 45.1587815
eave_height_m: 3.9
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001580
quality:
  verdict: held
  held_reason: Latest Overture 2026-12-16.0 ML footprint 1585c43b 8.4x11.8m/98.5m2 long axis N-S contradicts
    nomination 20x24ft church S long elevation + vestibule east (~60m2); identity plausible (Rock Creek
    Church place inside) but footprint-fit 1.5/5, held pending footprint redraw/rematch.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'HELD independent review: footprint 9x12m/98m2 contradicts 20x24ft church plus vestibule
    in Sec7; oversize rectangle - rematch'
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable)'
sculpt: sculpt.py
source_script: pipeline/manual/75001580.py
model_file: models/oregon/clackamas/models-by-gers/1585c43b-9728-472d-aad2-525eed043001.gltf
index: models/oregon/clackamas/index.yaml
---

# 75001580 — Rock Creek Methodist Church

W of Molalla off OR 211, Molalla, Clackamas County, Oregon.

Status **held** — held: Latest Overture 2026-12-16.0 ML footprint 1585c43b 8.4x11.8m/98.5m2 long axis N-S contradicts nomination 20x24ft church S long elevation + vestibule east (~60m2); identity plausible (Rock Creek Church place inside) but footprint-fit 1.5/5, held pending footprint redraw/rematch.. GERS `1585c43b-9728-472d-aad2-525eed043001`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001580.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD independent review: footprint 9x12m/98m2 contradicts 20x24ft church plus vestibule in Sec7; oversize rectangle - rematch

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: held (DEMOTED from publishable)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001580 — Rock Creek Methodist Church, Molalla**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st rectangular 20x24ft frame church,shiplap,3 double-hung 9-light windows N+S,blind E,W double-door entrance,added vestibule,photo S
Model: eave 3.9 m, total 6.6 m; GERS 1585c43b-9728-472d-aad2-525eed043001; Overture footprint area 98 m2, queue height 2.918651580810547, floors None, match score 64.8. Bespoke script pipeline/manual/75001580.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/75001580.py; models/oregon/by-gers/1585c43b-9728-472d-aad2-525eed043001/model.gltf; models/oregon/by-gers/1585c43b-9728-472d-aad2-525eed043001/metadata.json; render1; render2; 75001580-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED from publishable)
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: DEMOTED held: footprint 9x12m/98m2 rectangle vs 20x24ft (45m2) church+later vestibule; roof pitch lowered (TOTAL 6.6->5.9) and tall 9/6 window band added per S photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD independent review: footprint 9x12m/98m2 contradicts 20x24ft church plus vestibule in Sec7; oversize rectangle - rematch
