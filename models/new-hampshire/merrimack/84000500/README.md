---
nrhp_ref: 84000500
name: 2 1/2 Beacon Street
state: new-hampshire
county: merrimack
city: Concord
address: 2 1/2 Beacon St.
gers_id: 951c94f1-5fda-402a-84d8-7ebe4de510b5
overture_version: 2
status: finished
held_reason: null
lon: -71.54254325
lat: 43.211685625
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000500
sculpt: sculpt.py
anchor:
  lon: -71.54254325
  lat: 43.211685625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f6251b0fb6e251c0116e32aa0c9b454033a6608db3e251c040be840a0e9b4540f5bd86e0b8e251c030f5f3a6229b45403b1c5da5bbe251c0bfb51325219b454006f52d73bae251c05d8c81751c9b4540a0e1cd1abce251c0637d03931b9b454071917bbabae251c089230f44169b454054c6bfcfb8e251c0959d7e50179b4540f6251b0fb6e251c0116e32aa0c9b4540
  bbox:
  - -71.542731
  - 43.211324
  - -71.542209
  - 43.211995
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 608e3c9a-8b64-4110-ab5b-ff1107b05948
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000500 — 2 1/2 Beacon Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; identity_held: reassigned from top candidate by dimension convergence, NRHP point 15.8m from chosen footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

NH State Prison cabinet shop: 1860 two-story brick building, existing form rectangular 40ft wide x 240ft long, 15 bays of 16ft8in, typically 4 windows/doors per bay (2 per floor), 1868 north/west one-story boiler/drying addition 62x32ft, originally flat roof, slight pitched section later south half, granite lintels, east-side original doors, arched masonry openings Tremont St end. Photo viewed: Tremont end + long side, arched opening, tall sash with granite lintels.

## Match decision

REJECTED top f2516695 106.6m2 dist11.1m (small house, wrong identity/size for 240ft shop) and cea16965 724.8m2. Reassigned 951c94f1 v2 score24.2 dist15.8m area1193.9m2: 74.5m long (=244ft) x ~14.6m with 19.3x10.2m west addition matching 62x32ft; identity confident by dimensions, identity_held flagged per reassignment.
Anchor = footprint ring vertex-mean (-71.54254325, 43.211685625), never the NRHP point
(-71.54265246999995, 43.21147370600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 110.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.
5. Fix: two windows per floor per bay (four per bay, 15 bays, regular paired rhythm both long walls), granite lintels over every opening, east-side doors in bay rhythm, boiler/drying addition fenestrated on long/end walls with door. Judge 3.20 HELD; awaiting re-judge.

Heights eave 7.6 m / total 8.4 m from nomination form/dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84000500 2 1/2 Beacon Street
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 4/2/3/4/3 = 3.20
Final scores: 4/2/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Each of the 15 bays has only one window per floor; Section 7 says typically two per floor (four per bay) — double the long-wall openings and add east-side doors.
footprintProblem: unsure-match

Identity by dimension convergence is strong despite the 15.8m point offset: 74.5m length matches 240ft, width and 19.3x10.2m one-storey addition match 40ft and 62x32ft, so reassignment over the small house candidate is justified.
Two-storey brick massing, flat roof with slight pitched section over one half, and arched Tremont-end opening match text and photo.
Opening rhythm is half the documented density and granite lintels are missing, leaving long walls far blanker than the nomination describes.
Brick/red palette and dark roof are correct; boiler/drying addition is present but unfenestrated on its long side.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: East doors are coplanar over lower windows in the same bays; remove the underlying windows at door positions and confirm the reassigned identity.
footprintProblem: unsure-match
Improvement from 3.20: two windows per floor per bay across 15 bays with granite lintels, east doors and fenestrated boiler/drying addition give the documented opening density and regular paired rhythm.
Massing/dimension convergence (74.5 m length, addition size) supports identity despite 15.8 m point offset; brick/dark-roof palette correct, door/window overlap is the main detail defect.
