---
nrhp_ref: '78002278'
nrhp_refs_all:
- '78002278'
name: Benton County Courthouse
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: NW 4th St. between Jackson and Monroe Sts.
gers_id: 1e8bdad0-0559-4b07-b38a-a9f939a719d8
status: finished
publishable: true
held_reason: null
lon: -123.2623574
lat: 44.5652773
eave_height_m: 11.5
total_height_m: 21.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002278
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78002278.py
model_file: models/oregon/benton/models-by-gers/1e8bdad0-0559-4b07-b38a-a9f939a719d8.gltf
index: models/oregon/benton/index.yaml
---

# 78002278 — Benton County Courthouse

NW 4th St. between Jackson and Monroe Sts., Corvallis, Benton County, Oregon.

Status **finished**. GERS `1e8bdad0-0559-4b07-b38a-a9f939a719d8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002278.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002278 — Benton County Courthouse, Corvallis**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: High Victorian Italianate H-plan courthouse 73x116ft,end blocks 3st+basement centre 2st,granite basement,brick/stucco,central clock tower,photo E front
Model: eave 11.5 m, total 21.0 m; GERS 1e8bdad0-0559-4b07-b38a-a9f939a719d8; Overture footprint area 814 m2, queue height None, floors 7, match score 63.8. Bespoke script pipeline/manual/78002278.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/78002278.py; models/oregon/by-gers/1e8bdad0-0559-4b07-b38a-a9f939a719d8/model.gltf; models/oregon/by-gers/1e8bdad0-0559-4b07-b38a-a9f939a719d8/metadata.json; render1; render2; 78002278-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: clock tower enlarged/heightened toward E entrance pavilion per E photo/Sec7 (tower over pediment, clock block, pyramidal roof). Regenerated bespoke script (no procedural generator), render3 saved: render3.
