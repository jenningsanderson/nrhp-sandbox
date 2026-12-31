---
nrhp_ref: 88000658
name: New Hampshire Savings Bank Building
state: new-hampshire
county: merrimack
city: Concord
address: 97 N. Main St.
gers_id: 00ebc59a-0ebe-4724-82e6-f61185c1141d
overture_version: 1
status: finished
lon: -71.53680385
lat: 43.20667685
eave_height_m: 18.5
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000658.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000658.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000658
sculpt: sculpt.py
anchor:
  lon: -71.53680385
  lat: 43.20667685
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001713f6485ee251c0e855f88e759a454041953f845de251c079509a17719a4540dffb1bb457e251c036412f37739a4540b579d27858e251c0a5468dae779a45401713f6485ee251c0e855f88e759a4540
  bbox:
  - -71.5370047
  - 43.2065763
  - -71.536603
  - 43.2067774
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 2036db1e-91d2-4ca3-8af1-cdb243a89aed
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000658 — New Hampshire Savings Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1926-27 five-story Italian Renaissance Revival granite bank, SW corner N Main/Capitol, faces east. Lower two stories banking: central two-story arched east entrance flanked 12-light windows, small 6/6 above; north three two-story arched windows + office entrance near NW; stone cornice/foliate band between floors 2-3, quoins, modillion cornice/frieze inscription, upper three floors six 6/6 east windows each, regular 6/6 north/west, south brick/stucco U-infill 4x 8/8 upper, gravel flat roof, two south chimneys. Photo1 viewed looking SW at east+north.

## Match decision

Confident: score90.0 dist0.0 area457.3m2 point-in-footprint, 15.6x29.7m rectangle matching 5000sqft parcel/corner siting; next candidate 905m2 south rejected as neighbouring block. Chosen GERS `00ebc59a-0ebe-4724-82e6-f61185c1141d` v1, score 90.0,
dist 0.0 m, area 457.3 m². Anchor = footprint ring
vertex-mean (-71.53680385, 43.20667685), never the NRHP point [-71.53673008799996, 43.20669806700005].

## Model / stages / palette / heights

Frame: u 15.7m along east facade S->N at 104.2deg, v 29.7m westward depth, east front v=-14.84.

1. Massing: footprint-rooted main block/roof/tower forms per nomination.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Refinement: cornices/bands/chimneys/steps/porch/tower detail as documented;
   lettering not modelled.

Eave 18.5m/total 19.2m: five stories, tall two-story banking base, from photo proportion vs 15.7m east front; no Overture height. Gaps/inference flagged in match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 88000658 New Hampshire Savings Bank Building
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 4/4/3/3/5 = 3.80
Verdict: PASS
Largest discrepancy: Soften the thick dark roof slab/parapet and warm the granite palette; south/west elevations are comparatively blank.
footprintProblem: none
Section 7/photos: 5-story granite Italian Renaissance Revival bank, two-story arched east entrance flanked by tall windows, three two-story north arches, dividing cornice between floors 2-3, quoins, modillion cornice, six 6/6 east windows per upper floor, flat gravel roof.
Model reproduces massing, arch counts, regular upper bay rhythm on all elevations, dividing/top cornices, quoins and two chimneys; no window-regularity regression.
Granite renders tan and roof slab is heavy/dark; foliate band/inscription detail is only band-approximated (lettering acceptably omitted).
Footprint 457 m2 matches the documented 5,000 sq ft parcel and corner siting; identity confident.
