---
nrhp_ref: '80003313'
nrhp_refs_all:
- '80003313'
name: Parrott, Moses, House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 1772 SE Jackson St.
gers_id: f7f05ef8-2ce6-4dd1-b22e-71784da0d573
status: held
publishable: false
held_reason: HELD footprint 397m2 bbox39x17m vs text 34x50ft (158m2);polygon appears merged/elongated
  beyond house
lon: -123.351795
lat: 43.1987237
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003313
quality:
  verdict: held
  held_reason: HELD footprint 397m2 bbox39x17m vs text 34x50ft (158m2);polygon appears merged/elongated
    beyond house
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint 2.5x text plan
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 397m2 bbox39x17m vs text 34x50ft (158m2);polygon
    appears merged/elongated beyond house | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/80003313.py
model_file: models/oregon/douglas/models-by-gers/f7f05ef8-2ce6-4dd1-b22e-71784da0d573.gltf
index: models/oregon/douglas/index.yaml
---

# 80003313 — Parrott, Moses, House

1772 SE Jackson St., Roseburg, Douglas County, Oregon.

Status **held** — held: HELD footprint 397m2 bbox39x17m vs text 34x50ft (158m2);polygon appears merged/elongated beyond house. GERS `f7f05ef8-2ce6-4dd1-b22e-71784da0d573`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003313.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 2.5x text plan

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Footprint mismatch: footprint 2.5x text plan

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 397m2 bbox39x17m vs text 34x50ft (158m2);polygon appears merged/elongated beyond house | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003313 — Parrott, Moses, House, Roseburg**

Verdict: held — HELD footprint 397m2 bbox39x17m vs text 34x50ft (158m2);polygon appears merged/elongated beyond house
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Parrott House 1891 Eastlake 2st frame 34x50ft,NW bowed double piazza octagonal tower bracketed conical roof,L gable + hip kitchen wing,drop/diagonal siding imbricated gables,paired windows,photo W/NW tower piazza
Model: eave 6.8 m, total 10.6 m, 2 modelled floor(s), gable roof; GERS f7f05ef8-2ce6-4dd1-b22e-71784da0d573; Overture footprint area 397 m2, queue height 5.411841869354248, floors None, match score 85.3. Bespoke features in script: tower_corner(b,FRONT,-1,3.6,8.4,2.8,octagon=True); porch_front(b,FRONT,0.6,2.0,3.2,5)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Footprint mismatch: footprint 2.5x text plan. Separate reviewer follows.
Files: pipeline/manual/80003313.py; models/oregon/by-gers/f7f05ef8-2ce6-4dd1-b22e-71784da0d573/model.gltf; models/oregon/by-gers/f7f05ef8-2ce6-4dd1-b22e-71784da0d573/metadata.json; render1; render2; 80003313-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed: footprint 39x17m/397m2 vs 34x50ft house, point 42m away; octagonal tower kept on held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 397m2 bbox39x17m vs text 34x50ft (158m2);polygon appears merged/elongated beyond house
