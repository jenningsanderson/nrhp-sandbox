---
nrhp_ref: 79000215
name: Rossiter, William, House
state: new-hampshire
county: sullivan
city: Claremont
address: 11 Mulberry St.
gers_id: b9771f8d-0840-43ec-9842-0019bf8d175d
overture_version: 4
status: finished
held_reason: null
lon: -72.34411675
lat: 43.372561617
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000215
sculpt: sculpt.py
anchor:
  lon: -72.34411675
  lat: 43.372561617
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000031202004091652c0e3772ee7adaf4540d44334ba031652c0d76d50fbadaf4540b1e07ec0031652c0b7a4598fb1af4540b6df3543051652c0a5677a89b1af454057c0f341051652c03a41f6d5b0af454078fd9309091652c0c3c8dcc6b0af454031202004091652c0e3772ee7adaf4540
  bbox:
  - -72.3443016
  - 43.3724946
  - -72.3439775
  - 43.3726062
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000215 — Rossiter, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: assumptive identity_held (nearest <=25m).

## Evidence (Section 7 read; Photos PDF viewed)

Three connected buildings: c.1813 Federal I-house one room deep, 2.5 stories, five bays, roof altered Greek Revival to monumental tetrastyle Doric portico two stories with full entablature over southeast elevation, eight-panel door with sidelights/transom/fluted pilasters, 12/12 sash (lower replaced 12/1), two chimneys behind ridge, asphalt shingles; Greek Revival ell on northwest, four rooms square two stories central stove chimney, smaller stairwell/porch addition; early-20th-c. two-stall garage. Photos front SE, front+SW, rear NW+NE viewed (garage west, ell centre, main east, rear sunporch).

## Match decision

Chosen b9771f8d nearest (6.9m,269.6m2,score33.1) at 11 Mulberry St; long L footprint matches main+ell+garage composite. Assumptive nearest <=25m, identity_held.
Chosen GERS `b9771f8d-0840-43ec-9842-0019bf8d175d` v4, score 33.1, dist 6.9 m, area 269.6 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.34411675, 43.372561617), never the NRHP point (-72.34427374299997, 43.37243238800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 1°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 7.0 m / total 9.8 m. Eave/portico entablature 7.0m, ridge 9.8m from 2.5-story I-house and photos.
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.

5. Fix round (stage-5, after HELD judge verdict): formed the monumental Greek Revival portico properly — open portico in front of the 5-bay wall (was enclosed), deck, four Doric columns with bases/capitals, stepped architrave/frieze/cornice entablature and a triangular pediment with tympanum roundel; door sidelights/transom added. Window regularity/silhouette checked, no regression.

## Judge reviews

# Judge review — 79000215 Rossiter, William, House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Form the portico pediment/entablature properly: tetrastyle columns currently carry a plain gable roof strip, not the monumental Greek Revival portico.
footprintProblem: merged

Three-part composition (I-house main, Greek Revival ell, two-stall garage) and rear sunporch follow nomination/photos.
Four Doric columns, entablature band, 5-bay front behind portico and two chimneys behind ridge are present.
Portico roof/pediment geometry is weak and front windows sit deep behind columns; ell stairwell/porch addition simplified.
Nearest-footprint L outline matches composite; assumptive identity caps footprint fit.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Ell stairwell/porch addition still simplified and portico pediment slightly overscaled vs photo.
footprintProblem: merged
Open tetrastyle portico now formed with deck, Doric bases/capitals, stepped entablature, pediment/roundel and door sidelights/transom — the prior largest discrepancy is fixed.
5-bay front and two chimneys remain regular; no window/silhouette regression vs stage 3. Improvement 3.40→3.60; merged composite footprint caps fit at 3.
