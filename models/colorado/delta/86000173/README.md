---
nrhp_ref: 86000173
name: US Post Office and Federal Building--Delta Main
state: colorado
county: delta
city: Delta
address: 360 Meeker St.
gers_id: 6e3e26a5-956b-4a67-bea8-ce6acff1f6ab
overture_version: 4
status: finished
held_reason: null
lon: -108.06912266666666
lat: 38.74198933333333
eave_height_m: 7.7
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000173
sculpt: sculpt.py
anchor:
  lon: -108.06912266666666
  lat: 38.74198933333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a59f70766b045bc0f6d37fd6fc5e4340aaf413ce6e045bc0c64fe3defc5e43407a7077d66e045bc0239f573cf55e4340f33cb83b6b045bc083a7902bf55e43400b7f86376b045bc08c852172fa5e43408d5da27a6b045bc05c01857afa5e4340a59f70766b045bc0f6d37fd6fc5e4340
  bbox:
  - -108.069265
  - 38.741857
  - -108.069044
  - 38.742092
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000173 — US Post Office and Federal Building--Delta Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed (west front + detail))

Rectangular two-story flat-roofed Starved Classicism post office/federal building, tan brick on concrete foundation, flat composition roof. Symmetrical west facade: central entrance flanked by two windows on either side (photo: tall multi-lite windows both floors, raised entrance with steps, marble banding). Marble molding/parapet bands and window sills, three large marble Art-Deco flora relief panels, iron lamps flanking entrance.

## Match decision

Point-in-footprint score 90.0, next candidate 8.2 (margin 81.8) — unambiguous.
Chosen GERS `6e3e26a5-956b-4a67-bea8-ce6acff1f6ab` v4, score 90.0, dist 0.0 m,
area 485 m², sources Microsoft ML Buildings, Overture height 7.694578170776367.
Anchor = footprint ring vertex-mean (-108.06912266666666, 38.74198933333333), never the NRHP point [-108.06905782999996, 38.74188818400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.9×19.1 m block (u at 89.6°, front N), two-story flat-roof block with parapet band.
2. Openings/features: five-bay west front, central door, tall windows both floors; side windows inferred regular.
3. Refinement: marble bands, relief panels as accent boxes, entrance steps/lamps.

Heights eave 7.7 m / total 8.2 m — Eave 7.7m from Overture height 7.69m + two-story form in photo; total 8.2m parapet.
Gaps/inference: side/rear fenestration not in viewed photos; regular rhythm inferred. Overture height 7.69m corroborates eave. Mapillary not used.

## Judge reviews

# Independent judge — delta/86000173

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: Marble Art-Deco relief panels generic boxes; side/rear fenestration inferred regular.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
