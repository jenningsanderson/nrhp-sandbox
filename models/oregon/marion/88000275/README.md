---
nrhp_ref: '88000275'
nrhp_refs_all:
- '88000275'
name: Chemeketa Lodge No. 1 Odd Fellows Buildings
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 185--195 High St. NE
gers_id: 7a816ec3-e057-4e4b-b542-2fb4797a92ac
status: held
publishable: false
held_reason: HELD four interconnected structures of differing heights/dates in one 1273m2 footprint;uniform
  3st model misstates 1st annexes
lon: -123.0372549
lat: 44.9405833
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000275.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000275.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000275
quality:
  verdict: held
  held_reason: HELD four interconnected structures of differing heights/dates in one 1273m2 footprint;uniform
    3st model misstates 1st annexes
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: four structures merged
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: held — HELD four interconnected structures of differing heights/dates
    in one 1273m2 footprint;uniform 3st model misstates 1st annexes | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/88000275.py
model_file: models/oregon/marion/models-by-gers/7a816ec3-e057-4e4b-b542-2fb4797a92ac.gltf
index: models/oregon/marion/index.yaml
---

# 88000275 — Chemeketa Lodge No. 1 Odd Fellows Buildings

185--195 High St. NE, Salem, Marion County, Oregon.

Status **held** — held: HELD four interconnected structures of differing heights/dates in one 1273m2 footprint;uniform 3st model misstates 1st annexes. GERS `7a816ec3-e057-4e4b-b542-2fb4797a92ac`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000275.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

four structures merged

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Footprint mismatch: four structures merged

## Judge / review summary

Review verdicts: Verdict: held — HELD four interconnected structures of differing heights/dates in one 1273m2 footprint;uniform 3st model misstates 1st annexes | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000275 — Chemeketa Lodge No. 1 Odd Fellows Buildings, Salem**

Verdict: held — HELD four interconnected structures of differing heights/dates in one 1273m2 footprint;uniform 3st model misstates 1st annexes
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Chemeketa Odd Fellows:4 interconnected structures,1900 3st Richardsonian Romanesque temple/opera 80x110ft stone/brick cement facing,1921 3st stage terminal/hotel S,1st annexes,corner tower removed 1937 (photo historic tower;1936 photo no tower,arched top windows),E/N facades
Model: eave 11.5 m, total 12.4 m, 3 modelled floor(s), flat roof; GERS 7a816ec3-e057-4e4b-b542-2fb4797a92ac; Overture footprint area 1273 m2, queue height 9.526973724365234, floors None, match score 85.4. Bespoke features in script: band(b,10.7,11.55,'trim',0.18); band(b,4.2,4.7,'trim',0.14)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Footprint mismatch: four structures merged. Separate reviewer follows.
Files: pipeline/manual/88000275.py; models/oregon/by-gers/7a816ec3-e057-4e4b-b542-2fb4797a92ac/model.gltf; models/oregon/by-gers/7a816ec3-e057-4e4b-b542-2fb4797a92ac/metadata.json; render1; render2; 88000275-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed: 4 interconnected structures one footprint; cornice kept. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD four interconnected structures of differing heights/dates in one 1273m2 footprint;uniform 3st model misstates 1st annexes
