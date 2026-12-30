---
nrhp_ref: '73002340'
nrhp_refs_all:
- '73002340'
name: Yaquina Head Lighthouse
state: oregon
county: Lincoln
county_slug: lincoln
city: Newport
address: Yaquina Head, about 4 mi. N of Yaquina R. entrance
gers_id: 99bc5eac-f68f-4d0f-80bf-436a02588c8d
status: finished
publishable: true
held_reason: null
lon: -124.079421
lat: 44.6767345
eave_height_m: 4.0
total_height_m: 29.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73002340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73002340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73002340
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/73002340.py
model_file: models/oregon/lincoln/models-by-gers/99bc5eac-f68f-4d0f-80bf-436a02588c8d.gltf
index: models/oregon/lincoln/index.yaml
---

# 73002340 — Yaquina Head Lighthouse

Yaquina Head, about 4 mi. N of Yaquina R. entrance, Newport, Lincoln County, Oregon.

Status **finished**. GERS `99bc5eac-f68f-4d0f-80bf-436a02588c8d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73002340.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73002340 — Yaquina Head Lighthouse, Newport**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 93ft painted conical brick tower on 22ft octagonal base,attached Stick workroom,black lantern/gallery,small shaft windows,photo tower/workroom E/N; footprint 46m2 is tower+part workroom
Model: eave 4.0 m, total 29.5 m; GERS 99bc5eac-f68f-4d0f-80bf-436a02588c8d; Overture footprint area 46 m2, queue height 28.0, floors None, match score 51.3. Bespoke features in script: prism(b,b.cx,b.cy,2.3,0,25.5,'wall',n=18);prism(b,b.cx,b.cy,2.7,25.5,26.3,'accent',n=18);cone(b,b.cx,b.cy,2.2,27.8,29.5,'accent',n=18);prism(b,b.cx,b.cy,1.7,26.3,27.8,'glass',n=12)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/73002340.py; models/oregon/by-gers/99bc5eac-f68f-4d0f-80bf-436a02588c8d/model.gltf; models/oregon/by-gers/99bc5eac-f68f-4d0f-80bf-436a02588c8d/metadata.json; render1; render2; 73002340-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: tower shaft tapered in 3 stacked prisms (was straight cylinder), attached workroom block with hip roof and shaft windows added. Script pipeline/manual/73002340.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
