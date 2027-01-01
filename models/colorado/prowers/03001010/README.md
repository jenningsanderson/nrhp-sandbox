---
nrhp_ref: 786952
name: Holly City Hall
state: colorado
county: prowers
city: Holly
address: 119 E. Cheyenne St.
gers_id: 7f391d95-d81b-4873-8dc1-1f0446829bac
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -102.121964225
lat: 38.051761075
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001010
sculpt: sculpt.py
anchor:
  lon: -102.121964225
  lat: 38.051761075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009d8d4b0bcd8759c08d13baa69b0643404abd022ccd8759c0e1968fa4a40643409696917acf8759c0eda06d90a4064340b4c6455acf8759c0045ec1919b0643409d8d4b0bcd8759c08d13baa69b064340
  bbox:
  - -102.1220385
  - 38.0516226
  - -102.1218899
  - 38.0518995
publishable: false
footprint_problem: assumptive
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001010 — Holly City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF in cache)

One-story chalk-stone city hall, rectangular 49×73 ft, rear-sloping roof, concrete foundation, sandstone coping/sills/lintels, facade parapet stepping up over entry, side walls stepping down front to rear. Symmetrical three-bay facade, central steel door with sidelights/transom and lantern fixtures, paired six-over-six windows in side bays, cornerstone. East elevation five windows + pedestrian/roll-up doors, west seven windows, rear stucco four windows.

## Match decision

ASSUMPTIVE nearest: score 27.6 at 12.4 m. Rival candidate named Holly Volunteer Fire Department (25.6) rejected by name. Outline 30.4×12.4 m likely includes north garage; nomination 22.3×14.9 m modelled inside, flagged.
Chosen GERS `7f391d95-d81b-4873-8dc1-1f0446829bac` v4, score 27.6, dist 12.4 m,
area 377 m², sources Microsoft ML Buildings, Overture height 2.9380221366882324.
Anchor = footprint ring vertex-mean (-102.121964225, 38.051761075), never the NRHP point [-102.12182821999994, 38.05199631100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.3×14.9 m block (u at -88.7°, front E), one-story stone block, rear-sloping roof, stepped parapet.
2. Openings/features: 3-bay facade paired windows, side window rows.
3. Refinement: sandstone bands, entry steps, lanterns.

Heights eave 4.6 m / total 5.6 m — Eave 4.6m/total 5.6m parapet photo/text; Overture 2.94m artefact.
Gaps/inference: Garage not modelled; roof slope direction approximated. Mapillary not used.

## Judge reviews

# Independent judge — prowers/03001010

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Rear-sloping roof too dark/prominent vs stepped chalk-stone parapet facade; garage-inclusive outline modelled by text dims.
footprintProblem: assumptive; outline includes garage, text dims modelled
Pass bar: mean>=3.5, no category<3, footprint>=3.
