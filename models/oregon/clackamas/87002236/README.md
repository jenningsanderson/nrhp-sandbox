---
nrhp_ref: '87002236'
nrhp_refs_all:
- '87002236'
name: Lake Oswego Hunt Club Ensemble
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 2725 SW Iron Mountain Blvd.
gers_id: 09fa0e6f-cd57-470b-8499-d2dfced32ce1
status: held
publishable: false
held_reason: HELD ensemble footprint 3909m2 merges arena+barn+annexes (134m long); one roof volume cannot
  represent both
lon: -122.7058222
lat: 45.4130773
eave_height_m: 6.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002236
quality:
  verdict: held
  held_reason: HELD ensemble footprint 3909m2 merges arena+barn+annexes (134m long); one roof volume cannot
    represent both
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: merged ensemble
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: held — HELD ensemble footprint 3909m2 merges arena+barn+annexes
    (134m long); one roof volume cannot represent both | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/87002236.py
model_file: models/oregon/clackamas/models-by-gers/09fa0e6f-cd57-470b-8499-d2dfced32ce1.gltf
index: models/oregon/clackamas/index.yaml
---

# 87002236 — Lake Oswego Hunt Club Ensemble

2725 SW Iron Mountain Blvd., Lake Oswego, Clackamas County, Oregon.

Status **held** — held: HELD ensemble footprint 3909m2 merges arena+barn+annexes (134m long); one roof volume cannot represent both. GERS `09fa0e6f-cd57-470b-8499-d2dfced32ce1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002236.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged ensemble

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Footprint mismatch: merged ensemble

## Judge / review summary

Review verdicts: Verdict: held — HELD ensemble footprint 3909m2 merges arena+barn+annexes (134m long); one roof volume cannot represent both | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87002236 — Lake Oswego Hunt Club Ensemble, Lake Oswego**

Verdict: held — HELD ensemble footprint 3909m2 merges arena+barn+annexes (134m long); one roof volume cannot represent both
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Ensemble: arena 106x240ft bowstring arch trusses lean-to side aisles spectator seating,tongue-groove fir,adjoining barn 99x152+32x55 annexes,photo S/E arena arched end + N elevation long low aisle
Model: eave 6.0 m, total 10.5 m, 1 modelled floor(s), barrel roof; GERS 09fa0e6f-cd57-470b-8499-d2dfced32ce1; Overture footprint area 3909 m2, queue height 8.2, floors None, match score 95.4. Bespoke features in script: band(b,3.6,4.25,'accent',0.1)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Footprint mismatch: merged ensemble. Separate reviewer follows.
Files: pipeline/manual/87002236.py; models/oregon/by-gers/09fa0e6f-cd57-470b-8499-d2dfced32ce1/model.gltf; models/oregon/by-gers/09fa0e6f-cd57-470b-8499-d2dfced32ce1/metadata.json; render1; render2; 87002236-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed: arena+barn merged 134m; raised barrel peak toward photo arched end. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD ensemble footprint 3909m2 merges arena+barn+annexes (134m long); one roof volume cannot represent both
